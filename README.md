# Ansible Playbook Testing Pipeline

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

## Future Enhancements

- Security scanning integration
- Code coverage reporting
- Multi-environment testing
- Notification integration (Teams/Slack/Email)
- Automated production deployment approval workflows


#Pending requirements

1. Fix Molecule compatibility

My existing molecule-podman plugin fails during container creation. I must fix this rather than skip the Molecule quality gate. The Ansible 2.19 downgrade did not resolve it.

2. Molecule regression tests

Execute developer-defined tests and fail the Pull Request when existing behavior breaks.

3. Complete artifact collection

Add actual Molecule and Pytest results alongside the validation logs.

4. Team lead approval

Configure branch protection so passing required checks and an authorized reviewer approval are necessary before merging.
