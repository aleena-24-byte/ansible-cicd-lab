pipeline {
    agent any

    environment {
        VENV = "${WORKSPACE}/.venv"
        PATH = "${WORKSPACE}/.venv/bin:${env.PATH}"
        ANSIBLE_LOCAL_TEMP = "${WORKSPACE}/.ansible/tmp"
        ANSIBLE_HOME = "${WORKSPACE}/.ansible"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv "$VENV"
                    python -m pip install --upgrade pip

                    python -m pip install \
                        "ansible-core==2.22.1" \
                        ansible-lint \
                        yamllint \
                        "molecule==26.12.0" \
                        "molecule-podman==2.0.3" \
                        "testinfra==6.0.0"

                    python -m pip check
                    echo "Applying molecule-podman HOME conditional compatibility fix..."
                    python - <<'PY'
from pathlib import Path 
import sysconfig

package_dir = ( Path(sysconfig.get_paths()["purelib"]) / "molecule_podman/playbooks" )

files = ["create.yml", "destroy.yml"]

old = "when: (lookup('env', 'HOME'))" new = "when: lookup('env', 'HOME') | length > 0"

for filename in files: package_file = package_dir / filename


if not package_file.is_file():
    raise SystemExit(f"Package file not found: {package_file}")

content = package_file.read_text()

if old in content:
    package_file.write_text(content.replace(old, new))
    print(f"Successfully patched {filename}")

elif new in content:
    print(f"{filename} is already patched")

else:
    raise SystemExit(
        f"Expected HOME condition not found in {package_file}"
    )
print("All molecule-podman compatibility fixes completed.")
PY
                '''
            }
        }

        stage('Install Ansible Collections') {
            steps {
                sh '''
                    ansible-galaxy collection install \
                        -r requirements.yml
                '''
            }
        }

        stage('Verify Environment') {
            steps {
                sh '''
                    ansible --version
                    molecule --version
                    podman --version
                '''
            }
        }

        stage('YAML Validation') {
            steps {
                sh '''
                    mkdir -p reports
                    set -o pipefail
                    yamllint . 2>&1 | tee reports/yamllint.log
                '''
            }
        }

        stage('Ansible Lint') {
            steps {
                sh '''
                    set -o pipefail
                    ansible-lint playbooks/site.yml \
                        2>&1 | tee reports/ansible-lint.log
                '''
            }
        }

        stage('Ansible Syntax Check') {
            steps {
                sh '''
                    set -o pipefail
                    ansible-playbook playbooks/site.yml \
                        --syntax-check 2>&1 | tee reports/syntax.log
                '''
            }
        }

        stage('Molecule Regression Tests') {
            steps {
                sh '''
                    set -o pipefail
                    molecule test 2>&1 | tee reports/molecule.log
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts(
                artifacts: 'reports/*.log',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'Ansible CI pipeline completed successfully!'
        }

        failure {
            echo 'Ansible CI pipeline failed. Check the stage logs.'
        }
    }
}
