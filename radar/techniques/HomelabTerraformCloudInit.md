---
title: Homelab Terraform and Cloud-Init Provisioning
type: technique
created: 2026-05-26
last_updated: 2026-05-26
related: ["[[radar/techniques/PackerProxmoxTemplates]]", "[[radar/techniques/K3sOracleCloud]]", "[[radar/techniques/TerraformTesting]]"]
sources: ["https://dev.to/popefelix/setting-up-the-home-lab-terraform-and-cloud-init-fge"]
radar_quadrant: Techniques
radar_ring: Assess
radar_position: inner
---

# Homelab Terraform and Cloud-Init Provisioning

A provisioning pattern combining Terraform for infrastructure creation with cloud-init for first-boot VM configuration, producing repeatable and version-controlled VM provisioning without manual SSH or post-creation steps.

## The Two-Layer Model

VM provisioning has two distinct concerns:

1. **What infrastructure exists** — which VMs, networks, storage volumes, and firewall rules are created. Terraform owns this layer by calling the hypervisor or cloud API.
2. **What a VM does when it first boots** — which packages are installed, which users are created, which config files are written, which services are enabled. Cloud-init owns this layer by running a user-data script on first boot.

Terraform passes a cloud-init user-data block as part of the VM creation request. The VM self-configures on boot from that script, requiring no further SSH or manual intervention. The entire provisioning intent — infrastructure shape and OS configuration — lives in version-controlled files.

## How It Works

```
terraform apply
  └── creates VM via Proxmox / Oracle Cloud / DigitalOcean API
       └── passes cloud-init user-data block
            └── VM boots → cloud-init runs
                 ├── installs packages (docker, git, etc.)
                 ├── creates users and SSH keys
                 ├── writes config files
                 └── starts services
```

The same pattern works across any cloud-init-compatible host: Proxmox, Oracle Cloud Free Tier, DigitalOcean, Hetzner, AWS EC2, GCP Compute Engine.

## Distinction from Related Techniques

- **[[radar/techniques/PackerProxmoxTemplates]]** bakes a golden VM image before any VM exists. Terraform + cloud-init provisions from a base OS image at VM creation time. The approaches are complementary: Packer bakes the base; Terraform + cloud-init customises each instance.
- **[[radar/techniques/K3sOracleCloud]]** is a specific application of this pattern — the Terraform module for k3s on Oracle Cloud uses cloud-init to install k3s on first boot.

## Homelab Benefits

For self-hosted infrastructure, the pattern eliminates the "snowflake server" problem — VMs that have been manually configured over time and cannot be reproduced if lost. With Terraform + cloud-init, destroying and recreating a VM returns it to a known state in minutes.

## Radar Assessment

Homelab Terraform and Cloud-Init Provisioning sits in the **Assess** ring of the **Techniques** quadrant, at inner position. First studied via DEV Community article by Felix Pope (2024-08-01). Inner position reflects broad applicability to any VM-based homelab or cloud infrastructure, no additional tooling beyond Terraform (already in use via the Terraform Testing blip), and direct complementarity with Packer Proxmox Templates and k3s on Oracle Cloud already on the radar. Remaining gate before Trial is a completed provisioning pipeline where at least one VM is destroyed and recreated from Terraform state and cloud-init without manual SSH.
