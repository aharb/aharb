### “Why did it touch the lockfile?”

I’m Ahmad. Most of my work is on large content platforms. My current side project is figuring out how to give coding agents less room to surprise me.

[**scope.py**](https://github.com/aharb/aharb/blob/main/scope.py) answers one question before I read a diff. Did anything change outside the paths I asked for?

```console
$ python3 ~/tools/scope.py src/search tests/search
outside scope: 'package-lock.json'
```

Save the script outside the checkout and run it from the repo root. It compares the working tree with HEAD, includes untracked files unless ignored, and checks both sides of a rename. Use `--base main` to include committed changes since that revision.

Exit codes are `0` for in scope, `1` for unexpected paths and `2` for errors. It sees everyone’s changes, so start with a clean checkout.
