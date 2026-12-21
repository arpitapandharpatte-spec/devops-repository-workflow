# Repository Workflow Diagram

```mermaid
flowchart TD
    A[Project files] --> B[Create feature branch]
    B --> C[Make changes]
    C --> D[Commit and push]
    D --> E[Open Pull Request]
    E --> F[GitHub Actions CI]
    F --> G{Validation passed?}
    G -- Yes --> H[Review and merge to main]
    G -- No --> I[Fix errors on feature branch]
    I --> C
```
