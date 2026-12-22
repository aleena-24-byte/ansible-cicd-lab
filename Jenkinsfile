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

                    package_file = (
                        Path(sysconfig.get_paths()["purelib"])
                        / "molecule_podman/playbooks/destroy.yml"
                    )

                    content = package_file.read_text()

                    old = "when: (lookup('env', 'HOME'))"
                    new = "when: lookup('env', 'HOME') | length > 0"

                    if old not in content:
                        raise SystemExit(f"Expected condition not found in {package_file}")

                    package_file.write_text(content.replace(old, new))

                    print("Successfully patched molecule-podman destroy.yml")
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
