# Enterprise PKI — Two-Tier Certificate Authority

**Context:** IA462 · Fall 2026 · Authorized academic/training environment  
**Scope:** Implemented and validated a two-tier lab CA hierarchy

Configured certificate trust across Windows and pfSense by building a root CA with two subordinate issuing CAs, distributing public CA certificates, and validating endpoint trust.

## Tools and skills

AD CS, PKI, X.509, OpenSSL, Certificate signing requests, Group Policy, TLS, pfSense

## Trust architecture

```mermaid
flowchart TB
 R[Enterprise Root CA] --> P[pfSense Intermediate CA]
 R --> W[Windows Enterprise Issuing CA]
 P --> T[pfSense HTTPS server certificate]
 W --> C[Windows computer certificate]
```

The endpoint certificates are not additional CA tiers. Public CA certificates were distributed to establish trust; private keys were not distributed to clients.

## Deployment and validation

- Verified the Windows Enterprise Root CA and exported its public certificate.
- Created a subordinate request for pfSense and established its certificate chain.
- Configured a Windows enterprise issuing CA and distributed CA trust through Group Policy.
- Tested the pfSense HTTPS connection and certificate chain.
- Manually enrolled a Windows computer certificate and inspected its Certification Path status.

## Evidence to accompany this write-up

- CA hierarchy showing issuer/subject relationships only.
- pfSense HTTPS certificate chain and browser trust result.
- Windows computer certificate Certification Path showing a valid chain.

Evidence listed here is a suggested publication exhibit, not an assertion that the image is currently attached. Original course evidence and unredacted reports are withheld.

## Limitations

The root CA was online and domain-integrated for the exercise. Offline root protection, dedicated issuing servers, protected CA backups, revocation/recovery design and automated enrollment were not demonstrated as production controls.

## What I learned

Understand the difference between public trust material and private signing keys; verify the chain and endpoint identity, not just successful certificate issuance.

