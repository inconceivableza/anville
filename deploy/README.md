# Deploying Anville

> ✨ Written with AI assistance. The scripts and charts here have been tested as far as they can be without a host (see "What has been tested"), and nothing has yet been run against a real one. Ticket 26's runbook will record what actually happened, and this file should be corrected from it.

How a deployment is put together, and why, is in [docs/server-approach.md](../docs/server-approach.md). This file is how to do each thing.

Two words are used as that document uses them. A **host** is one Hetzner Cloud server running k3s. An **environment** is one installed copy of Anville: a namespace on a host, with its own hostname, database and secrets.

## What is here

| Path | What it is |
|---|---|
| `infra/hcloud-create.sh` | Creates a host, with `infra/cloud-init.yaml.template` as its first boot and `infra/firewall-rules.json` in front |
| `infra/install-k9s.sh` | Installs k9s on a host, with the operator's `k9` alias: run by its first boot, and by hand to change the version |
| `chart/anville/` | The Helm chart for one environment |
| `chart/anville-bootstrap/` | The Let's Encrypt issuers, installed once per host |
| `environments/<environment>/values.yaml` | What differs for that environment |
| `environments/<environment>/secrets.example.yaml` | What its GitHub Environment must hold. No values |
| `resolve-image-digest.sh` | Turns an image tag into a digest and the commit it was built from |
| `tunnel.sh` | Opens and closes the SSH tunnel to a host's k3s API |
| `deploy.sh` | Deploys one environment through that tunnel |
| `assert-version.sh` | Confirms from outside that the commit just deployed is the one being served |
| `publish-pathway.sh` | Publishes a document from `pathways/` to one environment through that tunnel |
| `check.sh` | Checks all of the above that can be checked without a cluster |

`.github/workflows/build.yml` builds the image, `.github/workflows/deploy.yml` runs the four deploy scripts in order, and `.github/workflows/publish-pathway.yml` opens the tunnel and runs `publish-pathway.sh`.

## Create a host

Each host has a **canonical name**, such as `anville-staging-01.vabl.dev`: `anville-<tier>-<number>` under a domain the operator controls, with the number never reused. It is the server's name in Hetzner, the host's own hostname and its reverse DNS, a label on its k3s node, and the name every environment on it uses to reach it. Its A record is made by hand.

Needs the `hcloud` CLI with a context for the Hetzner project the host belongs in, and two key pairs: the operator's own, and one made for the deploy workflow alone. Name the context after the project. The script uses only the context it is given, whichever is active, and refuses to run while `HCLOUD_TOKEN` is set, since that would override the context's token.

```sh
hcloud context create anville      # asks for an API token: in the Hetzner Console, that project's Security, API tokens, Read & Write
ssh-keygen -t ed25519 -N "" -C "anville deploy" -f ~/.ssh/anville-deploy

ADMIN_USER=<your account name> \
ADMIN_SSH_KEY_FILE=~/.ssh/id_ed25519.pub \
DEPLOY_SSH_KEY_FILE=~/.ssh/anville-deploy.pub \
deploy/infra/hcloud-create.sh anville anville-staging-01.vabl.dev staging
```

`hcloud-create.sh --render anville anville-staging-01.vabl.dev staging` prints the cloud-init and creates nothing. Before creating anything, the script refuses a name that already resolves, or that a server in the project already has. When it finishes it prints the next steps: the A record to make, how to wait for the first boot, how to confirm that 6443 is closed, and what each environment on the host needs.

The host's tier is fixed when it is created, and its first label must name it. A deploy refuses an environment of the other tier, and one whose values name another host.

## Add an environment

1. Copy an existing directory of `environments/` to `environments/<deployment>-<tier>/` and edit its `values.yaml`: the tier, the host (its canonical name), the hostname.
2. Create a GitHub Environment of the same name, holding what `secrets.example.yaml` lists. Generate each secret afresh. Give a production environment a required reviewer. Set a secret of more than one line (a private key, a known-hosts list) from its file, so its line breaks survive: `gh secret set BACKUP_SSH_KEY --env <environment> < <file>`. Pasted into the web form, a key can lose them, and is then unreadable (`error in libcrypto`).
3. Point the hostname at the host: a CNAME to the host's canonical name, or an A record with its address where the hostname is a zone's apex and the DNS provider cannot flatten a CNAME (Cloudflare can). In Cloudflare, DNS-only, not proxied. No AAAA record: a host serves over IPv4 only for now. The record must resolve before the first deploy, or no certificate can be issued.
4. For the backup, a Storage Box sub-account for this environment alone, so that its key can reach only this environment's dumps:
   1. In the Hetzner Console, the Storage Box's sub-accounts: create one whose home directory is named after the environment, with **SSH support** on and a password. Its user and host are `<box>-sub<N>` and `<box>-sub<N>.your-storagebox.de`. With SSH support off, every login is refused as `Permission denied ()`, with nothing in the brackets.
   2. Make a key pair for the backup alone, and install its public half with Hetzner's own command, which asks for the sub-account's password once:

      ```sh
      ssh-keygen -t ed25519 -N "" -C "<environment> backup" -f ~/.ssh/<environment>-backup
      cat ~/.ssh/<environment>-backup.pub | ssh -p 23 <box>-sub<N>@<box>-sub<N>.your-storagebox.de install-ssh-key
      ```

   3. Check that the key alone gets in: `sftp -P 23 -i ~/.ssh/<environment>-backup -o IdentitiesOnly=yes <box>-sub<N>@<box>-sub<N>.your-storagebox.de <<< ls`.
   4. Set `BACKUP_TARGET` to `sftp://<box>-sub<N>@<box>-sub<N>.your-storagebox.de:23/`, `BACKUP_SSH_KEY` from the private key file, and `BACKUP_KNOWN_HOSTS` from `ssh-keyscan -p 23 <box>-sub<N>.your-storagebox.de`, scanned by the sub-account's own host name.
5. Deploy.

Removing one is deleting its namespace, its directory and its GitHub Environment.

## Deploy

The image must exist first. `build.yml` pushes one for a `v*` tag or a manual run, and the package must be public: after the first push, set its visibility to public in the package's settings on GitHub, once.

```sh
gh workflow run build.yml --ref main
gh workflow run deploy.yml -f environment=whatever-you-do-staging -f tag=latest
```

`tag` may be a commit, a `v*` tag or `latest`. The workflow resolves it to a digest, opens the tunnel, checks the host's tier, applies the environment's secrets, installs cert-manager and the issuers if the host lacks them, installs or upgrades the environment, and then asks `https://<hostname>/healthz` which commit is answering. It fails if that is not the commit it deployed.

A deploy runs migrations, then `createcachetable` for the cache the workers share. It does not publish a pathway: see "Publish a pathway" below.

## After the first deploy

On the host, as the operator. `k` is short for `sudo k3s kubectl -n <environment>`.

```sh
k exec -it deployment/anville -- python manage.py createsuperuser --username operator --email ""
k exec deployment/anville -- python manage.py seed_observers --help    # staging only
```

The operator's account is given a username and no email address on purpose. Signing in to the site is by email (`ACCOUNT_LOGIN_METHODS`), so an account with no email can reach `/admin/`, where Django's own backend takes the username, and cannot reach the hub at all. The operator is then never walked into the consent flow, leaves no consent or answers among the participants' own, and `username == email` goes on meaning "this row is a participant". An email address on the account would also take that address out of use, since no participant can sign up with an address another user holds. To see what a participant sees, sign up an ordinary account. `/admin/` is served on the public hostname, so that password belongs with the environment's other secrets. Its sign-in refuses repeated wrong passwords as the site's does, so after five for one account the right one is refused too, for five minutes.

Then publish the environment's pathway, as below.

## Publish a pathway

```sh
gh workflow run publish-pathway.yml --ref main -f pathway=whatever-you-do.json -f environment=whatever-you-do-staging
```

Or on GitHub: Actions, `publish-pathway`, Run workflow. Choose the branch to publish from in "Use workflow from" (`--ref` above), then the pathway and the environment. The document is the one in `pathways/` on that branch, not the copy in the deployed image. The branch must hold the workflow, and the pathway list offered is the one in that branch's copy of it; GitHub cannot offer a list of branches any other way. It is sent into the environment's running pod and loaded there with `load_pathway`, so the deployed version checks it: a document that version cannot read is refused, and nothing changes. Publishing content that is already published changes nothing either. Each run waits for any deploy to finish first.

The pathway list is fixed in the workflow, since GitHub cannot list a directory for it. When a file is added to or removed from `pathways/`, change the workflow's `options` too: `check.sh`, and so the build workflow, fails until they match. The environment list is the repository's GitHub Environments, and one with no directory in `environments/` is refused.

Publishing is always this deliberate step. `load_pathway` publishes whatever file it is given, so run on every deploy it would overwrite a version published another way. Without GitHub, the same is `deploy/publish-pathway.sh <environment> <pathway>` with a tunnel and kubeconfig of your own, or on the host, with a copy of the document there:

```sh
k exec -i deployment/anville -c web -- sh -c 'cat > /tmp/p.json && python manage.py load_pathway /tmp/p.json' < pathways/whatever-you-do.json
```

## Set up email

An environment starts with fake email (see "Day to day"): nothing is delivered. Real email needs an SMTP provider, a sending domain that provider has validated, and two settings. The provider chosen for Anville is Mailjet (docs/server-approach.md, section 11), but nothing in the application is particular to it: any provider that offers SMTP on port 587 works the same way.

### Decisions to make

- **The provider account and key.** Each environment should have an API key of its own, so that it can be revoked without touching another environment and its sending can be seen apart. With Mailjet that is a subaccount per environment; check how many the plan in use allows.
- **The sending domain.** A subdomain kept for mail alone keeps the environment's bounces and complaints from affecting a domain that carries other mail. An existing domain that already sends mail can be used instead, but it then shares its reputation, and any records it already has must be extended, not duplicated. The environment's own hostname is usually unsuitable, since it is normally a CNAME, and a name that is a CNAME can hold no other record.
- **The address.** A no-reply address, or a mailbox someone reads, if replies are wanted.
- **Who receives it, on staging.** Staging's accounts use reserved example domains, which receive nothing: a message to one bounces, and bounces count against the sending domain. Real email from staging should reach only the real addresses of people who know they are testing, and those addresses are then real data on staging.

### What good delivery needs

- **SPF, DKIM and DMARC** for the sending domain, and the domain validated in the provider. Without them, mail is likely to be filtered as spam or refused, by Gmail and Yahoo in particular. The provider says which records to create; they go wherever the sending domain's DNS is hosted.
- **Port 587 open from the host to the provider.** Hetzner blocks outbound 25 and 465 on new accounts, and allows 587. To check from the host: `nc -vz <provider's SMTP host> 587`.

### Where each choice goes

| What | Where |
|---|---|
| The provider and its credentials | `EMAIL_URL`, a secret in the environment's GitHub Environment: `smtp+tls://<user>:<password>@<SMTP host>:587`. For Mailjet, the user and password are the API key and secret key, and the host is `in-v3.mailjet.com` |
| The sending address | `email.from` in the environment's `values.yaml`, as an address or as `Name <address>`. A deploy refuses an environment with `EMAIL_URL` and no `email.from`, since providers refuse Django's default `webmaster@localhost` |
| The test-system wording, on staging | `email.disclaimer` in `values.yaml`, which can be reworded but not emptied on a staging environment |
| The domain's records | The sending domain's DNS host |

### Turning it on

Set `email.from`, add `EMAIL_URL` to the GitHub Environment, and deploy: the pods restart, since a secret has changed. Then send a test to a mailbox you can read:

```sh
k exec deployment/anville -- python manage.py sendtestemail <your address>
```

It should arrive from the address in `email.from`, and on staging with `[TEST]` before the subject and the disclaimer at the top of the body. The message's headers (in Gmail, Show original) should show SPF, DKIM and DMARC passing, and the provider's statistics should show it sent. A new provider account may hold its first messages until the provider has reviewed it.

Sign-in's "Forgot your password?" sends its link through the same email, so without `EMAIL_URL` the link is written only to the pod's log.

To go back to fake email, delete `EMAIL_URL` from the GitHub Environment and deploy again. To stop sending at once, revoke the environment's key at the provider.

## Set up Google sign-in

An environment offers Google sign-in only when it is given a Google OAuth client. Without one, sign-in is by email and password alone, as before.

### The Google project

One Google Cloud project for Anville, and one OAuth client within it per environment. The project needs a Google account to own it, but no billing account and no API to enable: signing in uses OpenID Connect, which is not a billed API, so nothing here is charged. A plain Google account is enough; a Workspace account is needed only for the "Internal" audience, which Anville cannot use, since participants are not members of an organisation.

The account that owns the project controls sign-in for every environment that uses it. It should be an account the church holds, not a volunteer's personal one, and a second owner should be added so that it survives one person leaving.

The console's names for these pages have moved: what follows is under **Google Auth Platform**, which was "APIs & Services → OAuth consent screen", and clients are also still listed under "APIs & Services → Credentials". The labels quoted are the console's own, in its spelling.

1. **The project.** In the Cloud Console, the project picker, then "New project". Name it for Anville, not for one environment, since every environment's client lives in it.
2. **Get started.** Google Auth Platform asks for the app name, a user support email, the audience and a developer contact address before it will show anything else. The app name is what a participant sees on Google's consent page: "Sign in to continue to <app name>". Choose **External** as the audience; "Internal" is offered only to a Workspace organisation.
3. **Branding.** The same app name and support email, and the links Google shows beside them. Give the home page, the privacy notice and the terms, all on a domain listed under "Authorized domains" — for staging, `vabl.dev`. The links are optional while the app is in testing, and required to publish it. **Leave the app logo empty:** a logo is the one thing on this page that sends the app for brand verification, which is a review measured in days, and the consent page reads perfectly well without one.
4. **Audience.** It starts in "Testing", which admits only the accounts listed as test users — at most 100 — and whose sign-ins expire after about a week. That is the right state for staging, with the testers' own addresses listed. "Publish app" moves it to production, for anyone with a Google account; with only the scopes in step 5 that needs no review from Google and takes effect at once.
5. **Data access.** Add `openid`, `.../auth/userinfo.email` and `.../auth/userinfo.profile`, which is all allauth's Google provider asks for and all Anville needs. All three are non-sensitive, which is what keeps the app out of verification. Anything more — a sensitive or restricted scope — would need a review, and none of it is wanted here.
6. **Clients.** "Create client", of type **Web application**, named for the environment it belongs to. Under "Authorized redirect URIs" give exactly `https://<hostname>/accounts/google/login/callback/` — `https://anville.vabl.dev/accounts/google/login/callback/` for `whatever-you-do-staging`. Google matches these exactly, so the trailing slash matters. "Authorized JavaScript origins" stays empty: the exchange is made by Django, not by the browser.
7. **The secret.** Creating the client shows the client ID and the client secret, and the secret is shown in full only then. Put both straight into the environment's GitHub Environment (below). A secret that has been lost is replaced, not recovered.
8. **A client for development,** if wanted: a second client in the same project, with `http://localhost:8000/accounts/google/login/callback/` as its redirect URI. Google allows plain HTTP for `localhost` alone, and the port must match what `runserver` is using.

Repeat steps 6 and 7 for each new environment. One client could carry every environment's redirect URI instead, but a client per environment follows the rule `secrets.example.yaml` already states — every secret generated afresh for the environment, none reused — and means a staging leak does not reach production. Keep them in the one project: separate projects would mean a second branding page and a second domain verification for no gain.

The authorised domains on the Branding page have to be verified in Search Console by the account that owns the project before the app can be published. Doing that for `vabl.dev` once covers every environment under it. A domain verification and a brand verification are different things: the first is needed to publish, the second only if a logo is set, which step 3 avoids.

### Where each choice goes

| What | Where |
|---|---|
| The client ID and secret | `ANVILLE_GOOGLE_CLIENT_ID` and `ANVILLE_GOOGLE_CLIENT_SECRET`, secrets in the environment's GitHub Environment, listed as optional in its `secrets.example.yaml`. Both present, there is a Google button on sign in and sign up; either absent, there is none, and the Google pages are not found. A change takes effect at the next deploy |
| The redirect URI | The client itself, in the Cloud Console, from the environment's `hostname` in `values.yaml`. A hostname that changes needs the client changed to match |
| The app name, the support email and the links | The project's Branding page, once for every environment that shares the project |
| Who may sign in before the app is published | The project's Audience page, as test users |

## Day to day

```sh
k get pods
k logs deployment/anville                 # errors, and fake email
k logs deployment/anville -c migrate      # the last migration
k exec -it deployment/anville -- python manage.py changepassword <username>
k exec -it deployment/anville -- python manage.py dbshell
```

**k9s.** A terminal view of everything on the host: pods, logs, events, a shell in a container. After `ssh <operator>@<host>`, as the operator:

```sh
k9                              # every namespace
k9 --readonly                   # the same, changing nothing
```

`k9` is an alias in the operator's `~/.bashrc`, for `sudo k9s --kubeconfig /etc/rancher/k3s/k3s.yaml -A`. It runs through `sudo` since the kubeconfig is root's alone, and names the kubeconfig because `sudo` drops `KUBECONFIG` and root has no `~/.kube/config`; `k3s kubectl` finds it by itself, k9s does not.

Inside, `:ns` lists the namespaces (Enter on one narrows the view to it), `:pods` the pods, `l` shows a pod's logs, `s` opens a shell, `?` lists the keys and `:q` quits.

A host gets k9s and the alias on its first boot, from `infra/install-k9s.sh`. A host made before that, such as `anville-staging-01.vabl.dev`, gets them the same way, from a checkout on your own machine:

```sh
ssh <operator>@<host> 'sudo bash -s' < deploy/infra/install-k9s.sh
```

It installs the pinned release after checking its checksum, unless that version is already there, and gives the account that ran `sudo` the alias, replacing an earlier `k9` alias rather than adding a second. Unattended upgrades do not update it: to change the version, edit the version and the two checksums at the top of the script and run it on each host the same way.

**Fake email.** An environment with no `EMAIL_URL` secret delivers nothing: each message is written to the pod's log. On a staging environment it is written with the test-system disclaimer it would carry if it were sent: `[TEST]` before the subject, and the disclaimer at the top of the body. To see one, run `k exec deployment/anville -- python manage.py sendtestemail someone@example.com` and read the log. The log then holds whatever links the messages carried, which is acceptable only where the data is fake. A production environment cannot be deployed without `EMAIL_URL`. "Set up email" above turns real email on.

**Resetting a password.** A participant resets their own from sign-in's "Forgot your password?", which emails them a link. Where email is fake, or for an account with no email, the operator runs `changepassword`, as above. A participant's username is their whole email address (ticket 37), so that is what the command takes; the admin shows it. The operator's own account is the exception: a username of its own, and no email address.

**Changing a secret.** Change it in the GitHub Environment and deploy again. The pods restart only when a secret has changed. `POSTGRES_PASSWORD` is the exception: PostgreSQL reads it once, when its data is first created.

**Rotate the secret key.** Changing `DJANGO_SECRET_KEY` alone would sign everyone out and break whatever else was signed with the old key, such as the cookie that shows a link just issued. Observers' and coaches' links do not depend on it. Instead:

1. In the GitHub Environment, copy the current `DJANGO_SECRET_KEY` into `DJANGO_SECRET_KEY_FALLBACKS` (several old keys go comma-separated), and give `DJANGO_SECRET_KEY` a new value, generated as `secrets.example.yaml` says.
2. Deploy. New sessions and cookies are signed with the new key; those signed with the old one are still accepted.
3. Once the sessions signed with the old key have expired, two weeks after the deploy by default, delete `DJANGO_SECRET_KEY_FALLBACKS` and deploy again.

Remove the old key promptly, as Django's deployment checklist warns: while it is a fallback, anyone who holds it can still forge a session. If a key has leaked, skip the fallback and replace it outright, accepting that everyone is signed out.

**Expired sessions.** Sessions are kept in the database, each tied to an account, and nothing else removes the expired ones. A CronJob runs `clearsessions` each night, at 03:45 by default (`sessions.schedule`), clear of the backup's hour. To run it now: `k create job --from=cronjob/anville-clearsessions clearsessions-now`.

**Removing old data.** On unless `retention.enabled` is false. A CronJob runs `remove_old_data` each morning, at 08:30 UTC by default (`retention.schedule`). It emails each participant whose data is due to be removed, 12 months after they finished, a month before, and removes those told at least 30 days ago who have not chosen "Keep my data" on "Your consent" (ticket 145, ADR 0030). Removing deletes the account and everything with it, as withdrawing does, and cannot be undone except from a backup. Nobody is removed who was not told, so without `EMAIL_URL` it removes nothing, and addresses at example domains are never told. To run it now: `k create job --from=cronjob/anville-retention retention-now`.

**Feedback address.** A participant who has finished is offered a link to email feedback (ticket 137). It goes to `email.feedback` in the environment's `values.yaml`, or, left empty, to `email.from`, so someone should read whichever it is.

**Observer reminders.** Off unless `reminders.enabled` is true in the environment's `values.yaml`. Then a CronJob runs `send_reminders` each morning, at 08:00 UTC by default (`reminders.schedule`), and emails each observer who has not answered, once a week while their link works. Its links are made from `hostname`, so set that first, and without `EMAIL_URL` each reminder is only written to the log. Addresses at reserved example domains (`example.com` and the like) are skipped, so to see one on staging, add a person at an address you can read. To run it now: `k create job --from=cronjob/anville-reminders reminders-now`. Real observers need the production email provider and its processor agreement first.

**Letter emails.** On unless `letters.enabled` is false (on by default since 18 Dec). A CronJob runs `send_letter_emails` each morning, at 08:15 UTC by default (`letters.schedule`), and emails each participant whose sealed letter has reached its date, at their account's address, that it is ready, once; the email links to the letter through sign-in and never carries it. A date that passed while it was off is caught up once it is on, unless the letter has been opened since. The same hostname, `EMAIL_URL` and example-domain rules as reminders apply. To run it now: `k create job --from=cronjob/anville-letters letters-now`. Unlike reminders, which go to people who never signed up and stay off until ticket 62, it emails only the participant, at their own address.

## Backups

With `backup.enabled`, a CronJob dumps the database each night, checks that the dump can be read back, and sends it over SFTP to `BACKUP_TARGET`, keeping the newest 30. To run one now:

```sh
k create job --from=cronjob/anville-backup backup-now
k logs job/backup-now --follow
```

### Rehearse a restore

Into a scratch namespace on a host of the same tier. A production dump is never restored onto a staging host.

```sh
# 1. Fetch a dump from the Storage Box onto the host.
sftp -P 23 <sub-account>@<sub-account>.your-storagebox.de:<environment>-<time>.dump /tmp/restore.dump

# 2. A scratch environment: the same image, no hostname, so no ingress and no certificate.
DIGEST=$(sudo k3s kubectl -n <environment> get deployment anville -o jsonpath='{.spec.template.spec.containers[0].image}' | cut -d@ -f2)
sudo k3s kubectl create namespace restore-test
sudo k3s kubectl -n restore-test create secret generic anville \
  --from-literal=DJANGO_SECRET_KEY="$(openssl rand -hex 32)" \
  --from-literal=POSTGRES_PASSWORD="$(openssl rand -hex 32)"
```

The chart is installed with Helm, which is not on the host. From your own machine, with a copy of the host's kubeconfig and a tunnel of your own (`ssh -N -L 6443:127.0.0.1:6443 <you>@<host>`):

```sh
helm install anville deploy/chart/anville --namespace restore-test --set image.digest=$DIGEST \
  --set enrolment.required=false --wait
```

Then, on the host again:

```sh
# 3. Restore over the empty tables the migration made.
r="sudo k3s kubectl -n restore-test"
$r cp /tmp/restore.dump anville-postgres-0:/tmp/restore.dump
$r exec anville-postgres-0 -- pg_restore --clean --if-exists --no-owner -U anville -d anville /tmp/restore.dump

# 4. Look at it. From your own machine, through the tunnel: http://localhost:8000
kubectl -n restore-test port-forward service/anville 8000:80

# 5. Remove it, and the dump.
sudo k3s kubectl delete namespace restore-test
rm /tmp/restore.dump
```

Sign in as someone who exists in the dump and check that their answers are there.

## Check before committing

```sh
deploy/check.sh
```

It needs `shellcheck` 0.11 (`pip install shellcheck-py==0.11.0.1`; versions differ in what they flag), `helm` and `yq`. It renders the chart with every environment's values, and checks that `publish-pathway.yml` offers exactly the files in `pathways/`. The build workflow runs it, with that same shellcheck, before building an image. That check deploys nothing.

