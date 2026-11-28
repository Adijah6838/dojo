.PHONY: test mutate diff
test:   ; pytest -q tests
mutate: ; python tools/mutate.py
diff:   ; python tools/diff.py reference/semver_cli.py "ports/rust_semver/target/release/semver_rs"
