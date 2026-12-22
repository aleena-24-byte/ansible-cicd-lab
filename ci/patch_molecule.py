
from pathlib import Path
import sysconfig

package_dir = (
    Path(sysconfig.get_paths()["purelib"])
    / "molecule_podman"
    / "playbooks"
)

files = ["create.yml", "destroy.yml"]

old = "when: (lookup('env', 'HOME'))"
new = "when: lookup('env', 'HOME') | length > 0"

for filename in files:
    package_file = package_dir / filename

    if not package_file.is_file():
        raise SystemExit(f"File not found: {package_file}")

    content = package_file.read_text()

    if old in content:
        package_file.write_text(content.replace(old, new))
        print(f"Patched: {filename}")

    elif new in content:
        print(f"Already patched: {filename}")

    else:
        raise SystemExit(
            f"Expected condition not found in {filename}"
        )

print("Molecule Podman compatibility patch completed.")
