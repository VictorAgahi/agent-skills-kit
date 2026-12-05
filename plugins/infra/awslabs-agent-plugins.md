---
name: awslabs-agent-plugins
repo: https://github.com/awslabs/agent-plugins
license: Apache-2.0
commit: 4bbf7c24588b18c02b26beb076d9ea0b670b7b7e
installs: marketplace of 8 plugins; deploy-on-aws: skills 3, hook PostToolUse Edit|Write, MCP 3 (2 local uvx, 1 remote); aws-serverless: skills 7, hook PostToolUse, MCP 1 uvx with --allow-write
risks: all uvx MCPs at @latest (unpinned), aws-serverless with --allow-write on the AWS account, databases-on-aws has a prompt (LLM) hook after each DSQL transaction
verified: 2026-12-05
evidence: vendor claim
verdict: optional
why: AWS content from the vendor with light local validation hooks, but unpinned MCP servers and cloud write permissions: only for an AWS project, with a read-only profile.
---
## Details
Latest commit 2026-12-02, not archived, 957 stars. Plugins: amazon-location-service, aws-amplify, aws-serverless, aws-transform, codebase-documentor-for-aws, databases-on-aws, deploy-on-aws, sagemaker-ai.
deploy-on-aws (the most general): MCP awsiac (`uvx awslabs.aws-iac-mcp-server@latest`), awspricing (`uvx awslabs.aws-pricing-mcp-server@latest`), awsknowledge (http https://knowledge-mcp.global.api.aws). Hook PostToolUse Edit|Write: validate-drawio.sh, only validates .drawio files, exits immediately otherwise (python3 -I). Skills 3, 30 181 characters, frontmatter 1 656 (upper bound, local measurement).
aws-serverless: `uvx awslabs.aws-serverless-mcp-server@latest --allow-write`; hook validate-template.sh runs `sam validate --lint` if sam is installed, otherwise exits. 7 skills, 86 545 characters, frontmatter 4 267.
databases-on-aws: PostToolUse hook of type prompt on mcp__aurora-dsql.*__transact (one LLM call per transaction, not per turn); MCP aurora-dsql and cloudwatch via uvx @latest.
Overlap: none in the library.
Safe use: read-only AWS_PROFILE on a dev account, remove --allow-write, replace @latest with a fixed version.
Source read: .claude-plugin/marketplace.json, .mcp.json and hooks/hooks.json of deploy-on-aws, aws-serverless, databases-on-aws, validation scripts (grep).
## Unverified
Number of MCP tools exposed by each uvx server. Telemetry of the awslabs servers. The 5 other plugins not read.
