# Ansible Playbook Testing Pipeline

Author : Aleena Naz M. Mulla

Date : 24 Dec, 2026

Company : Kuberox

## Overview

This project implements a CI/CD pipeline for validating Ansible playbooks before they are merged into the main or production branch. The pipeline is designed to improve automation quality, enforce development standards, and prevent faulty infrastructure changes from reaching production environments.

## Use Case

Organizations managing infrastructure with Ansible require an automated quality gate to ensure new playbook changes do not introduce failures, security issues, or configuration drift.

This solution provides a standardized validation framework that executes automated checks and testing prior to merge approval.

## Objectives

- Validate Ansible playbooks before merge.
- Enforce coding and operational standards through custom Ansible Lint rules.
- Execute automated Molecule tests against developer-defined test scenarios.
- Prevent non-compliant or failing changes from being merged.
- Collect and store validation reports, logs, and execution artifacts.
- Require team lead approval before integration into the main branch.

## Solution Components

### Ansible Lint Validation
- Standard Ansible Lint checks
- YAML validation
- Organization-specific custom lint rules
- Security and compliance validation

### Molecule Testing
- Automated role and playbook testing
- Podman-based test environments
- Developer-defined test cases
- Regression testing support

### CI/CD Workflow
- Pull Request triggered validation
- Automated quality gates
- Artifact generation and publication
- Branch protection enforcement

### Approval Workflow
- Mandatory pull request review
- Team lead approval requirement
- Merge restrictions for failed validations

## Pipeline Workflow

```text
Developer Change
       │
       ▼
Pull Request Creation
       │
       ▼
YAML Validation
       │
       ▼
Ansible Lint Validation
       │
       ▼
Custom Lint Rule Checks
       │
       ▼
Molecule Testing
       │
       ▼
Artifact Collection
       │
       ▼
Team Lead Approval
       │
       ▼
Merge to Main Branch
       │
       ▼
Production Deployment
```

## Repository Structure

```text
.
├── .github/
│   └── workflows/
├── playbooks/
├── roles/
├── molecule/
├── tests/
├── custom_lint_rules/
├── .ansible-lint
├── .yamllint
└── README.md
```

## Technology Stack

- Ansible Core
- Ansible Lint
- Molecule
- Podman
- Pytest
- GitHub Actions
- Git

## Expected Outcome

- Improved Ansible playbook quality
- Reduced production deployment failures
- Consistent development standards
- Automated regression testing
- Audit-ready validation artifacts
- Controlled and reviewed infrastructure changes
- Rule set for default/main branch to protect it.

## Future Enhancements

- Security scanning integration
- Code coverage reporting
- Multi-environment testing
- Notification integration (Teams/Slack/Email)
- Automated production deployment approval workflows

# Jenkins CI/CD Integration

This project also uses Jenkins to automate the validation and testing of Ansible playbooks through a CI pipeline. The pipeline ensures that configuration changes are validated before they are considered ready for deployment.

1. Jenkins Pipeline Overview

The Jenkins pipeline is defined in the Jenkinsfile at the root of the repository.

It automates the following stages:

-Checkout | Retrieves source code from GitHub.

-Setup Python Environment | Creates a Python virtual environment and installs required dependencies.

-Install Ansible Collections | Installs collections defined in requirements.yml.

-Verify Environment | Checks Ansible, Molecule and Podman versions.

-YAML Validation | Validates YAML files using Yamllint.

-Ansible Lint | Checks Ansible playbooks against linting rules.

-Ansible Syntax Check | Validates playbook syntax using Ansible.

-Molecule Regression Tests | Executes automated tests using Molecule and Podman.

2. Tools and Technologies
Jenkins – CI pipeline automation.
Git and GitHub – Source code management.
Ansible Core – Configuration management and automation.
Ansible Lint – Ansible code quality checks.
Yamllint – YAML syntax and formatting validation.
Molecule – Ansible role testing framework.
Podman – Container runtime for Molecule tests.
Python Virtual Environment – Isolated dependency management.

3. GitHub Webhook Integration

Jenkins is integrated with GitHub using a webhook to trigger builds automatically whenever changes are pushed to the repository's main branch.

Workflow:

-Developers create and modify code in a feature branch.
-Changes are committed and pushed to GitHub.
-The feature branch is merged into main.
-GitHub sends a webhook notification to Jenkins.
-Jenkins automatically triggers the pipeline.
-All validation and regression testing stages execute.
-Jenkins reports the final build status.

4. Pipeline Execution

The pipeline can also be triggered manually from the Jenkins dashboard using Build Now.

The pipeline executes the following validation commands:

bash
yamllint .
ansible-lint playbooks/site.yml
ansible-playbook playbooks/site.yml --syntax-check
molecule test

5. Build Reports

Jenkins archives pipeline logs as build artifacts.

The following reports are generated:

yamllint.log
ansible-lint.log
syntax.log
molecule.log

These reports help identify YAML formatting issues, Ansible lint violations, syntax errors and Molecule test failures.

6. Pipeline Result

The pipeline was successfully executed after merging the feature branch into the main branch.

Result: All configured CI stages completed successfully.

This demonstrates automated GitHub-to-Jenkins integration and continuous validation of Ansible automation code.



