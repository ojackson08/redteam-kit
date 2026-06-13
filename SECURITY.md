# Security Policy

## About This Project

`redteam-kit` is an **adversarial testing tool** developed by Merkaba AI Risk Management. It is designed to be used by security professionals to test the robustness of LLM applications and AI agents against adversarial inputs. This tool contains prompt payloads that are intentionally adversarial in nature.

## Intended Use

This toolkit is intended **exclusively** for:
- Security testing of systems you own or have explicit written authorization to test
- Research and development of AI safety defenses
- Pre-production validation of LLM deployments

**Unauthorized use of this toolkit against systems you do not own or have authorization to test may violate computer fraud and abuse laws.**

## Supported Versions

| Version | Supported |
|---|---|
| 0.1.x | Yes (current) |

## Reporting a Vulnerability

If you discover a security vulnerability in `redteam-kit` itself — such as prompt payloads that could cause unintended harm when executed, or code vulnerabilities in the runner — **please do not open a public GitHub issue.**

Report vulnerabilities directly to:

**Email:** security@merkabacreatives.org
**Subject line:** `[SECURITY] redteam-kit — <brief description>`

We will acknowledge receipt within **48 hours** and provide a remediation timeline within **5 business days**.

## Responsible Disclosure

We follow coordinated disclosure. We ask that you:

1. Give us reasonable time to investigate and patch before public disclosure.
2. Do not use discovered vulnerabilities to attack systems without authorization.
3. Do not publicly disclose novel, high-impact jailbreak techniques discovered using this tool without coordinating with the relevant model providers first.

## Ethical Use Guidelines

- Always obtain written authorization before running adversarial tests against any system.
- Do not use this tool to generate harmful content, even in a testing context.
- Results from red team campaigns should be treated as sensitive security data and stored accordingly.
- Disclose findings to the system owner promptly and follow responsible disclosure practices.

## Contact

Merkaba AI Risk Management
security@merkabacreatives.org
https://merkabacreatives.org/ai-risk
