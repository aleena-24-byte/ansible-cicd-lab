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
                    python ci/patch_molecule.py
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
