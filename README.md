# open-tenant-manager

Register tenants with unique normalized slugs.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Use `register({}, "t1","Tea")` from app.py. The stored value becomes tea. Another tenant cannot claim the same slug regardless of case.

## Limitations

Local dictionary with stable identifiers. Concurrency, deletion and renaming need additional handling.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
