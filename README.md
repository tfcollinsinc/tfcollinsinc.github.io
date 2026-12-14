# tfcollinsinc documentation

The rendered documentation of projects in the tfcollinsinc organization, served at
<https://tfcollinsinc.github.io/>. One folder per project: `<project>/` is served at
`https://tfcollinsinc.github.io/<project>/`.

Nothing here is written by hand except `_tools/` and this file. Each project's CI builds its
own documentation and publishes the result into its folder; `index.html` is rewritten from the
folders that exist.

**Everything in this repository is public**, whatever the visibility of the project it came
from.

## Adding a project

1. Make a key pair for the project: `ssh-keygen -t ed25519 -N '' -C <project>-docs -f key`.
2. Add `key.pub` to this repository as a deploy key with write access, titled with the
   project's name (Settings, Deploy keys). One key per project, so one can be withdrawn.
3. Add the contents of `key` to the project's repository as the Actions secret
   `DOCS_DEPLOY_KEY`, then delete both files.
4. In the project's workflow, after the documentation is built into `site/`, on pushes to its
   main branch only:

   ```yaml
   - name: Publish to tfcollinsinc.github.io
     env:
       DOCS_DEPLOY_KEY: ${{ secrets.DOCS_DEPLOY_KEY }}
     run: |
       install -m 700 -d ~/.ssh
       printf '%s\n' "$DOCS_DEPLOY_KEY" > ~/.ssh/docs_deploy
       chmod 600 ~/.ssh/docs_deploy
       echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" >> ~/.ssh/known_hosts
       export GIT_SSH_COMMAND="ssh -i ~/.ssh/docs_deploy -o IdentitiesOnly=yes"
       git clone --quiet --depth 1 git@github.com:tfcollinsinc/tfcollinsinc.github.io.git pages
       pages/_tools/publish.sh <project> site "${GITHUB_SHA::7}"
   ```

A project that has GitHub Pages enabled on its own repository is served from there instead, at
the same address; its folder here is then not used.

## Removing a project

Delete its folder, run `python3 _tools/index.py`, commit, and remove its deploy key.
