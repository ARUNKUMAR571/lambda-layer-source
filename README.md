# Lambda Layer Source Repository

This repository contains:

- Python dependencies
- Shared utility modules
- Lambda Layer source code

The CI/CD pipeline:

1. Pulls source from GitHub
2. Builds Lambda Layer using CodeBuild
3. Creates ZIP package
4. Uploads ZIP to S3