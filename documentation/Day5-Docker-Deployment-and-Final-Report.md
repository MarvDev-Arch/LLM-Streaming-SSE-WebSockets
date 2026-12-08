# Day 5 – Comparison, Docker and Final Report

**Status: Completed**

## SSE vs WebSockets Comparison

| Feature | SSE | WebSockets |
|---|---|---|
| Communication | One-way | Two-way |
| Protocol | HTTP | WebSocket |
| Connection | Persistent HTTP connection | Persistent WebSocket connection |
| Keep-alive | Periodic heartbeat messages | Ping/pong frames |
| Reconnection | Automatic with EventSource | Requires manual implementation |
| Bidirectional | No | Yes |
| Firewall Support | Generally works with HTTP infrastructure | May require WebSocket proxy support |
| Browser Support | EventSource API | WebSocket API |
| Best Use Case | Notifications and LLM token streaming | Chat and interactive real-time applications |

## Docker Implementation

The following activities were completed:

- Created a Dockerfile.
- Created `requirements.txt`.
- Built the Docker image `llm-streaming-app:v2`.
- Started the application inside a Docker container.
- Tested the application through the browser.
- Verified the FastAPI Swagger documentation.

## Docker Deployment Scope

The Docker image serves the SSE application only.

To run the WebSocket or backpressure demonstrations, change the Dockerfile CMD to the appropriate application entry point:

- SSE: `sse.main:app`
- WebSocket: `websocket_app.main:app`
- Backpressure: `backpressure.main:app`

Each application can be run independently.

## Docker Security Improvements

Following mentor feedback, the Dockerfile was improved to include:

- A pinned Python base image.
- A dedicated non-root application user.
- A Docker HEALTHCHECK instruction.
- Application execution without root privileges.

## Automated Testing and CI

The project includes:

- Pytest automated tests for the home and SSE endpoints.
- GitHub Actions workflow.
- Dockerfile validation using Hadolint.
- Automated Docker image build.

The local automated tests passed successfully: **2 passed**.

## Learning Outcomes

- Differences between SSE and WebSockets.
- Docker image creation and container deployment.
- Container security and health monitoring.
- Automated testing with Pytest.
- CI automation using GitHub Actions.
- Managing application dependencies.

## Known Limitations

- The Docker image currently serves the SSE application only.
- WebSocket and backpressure demonstrations run independently.
- The backpressure implementation uses simulated tokens rather than a live LLM.
- The WebSocket implementation is a demonstration and does not include production-grade reconnection management.
- The project does not yet include integration with an actual LLM provider.

## Future Improvements

- Integrate a real LLM API for token generation.
- Containerize SSE and WebSocket applications separately.
- Add more automated tests for WebSocket and backpressure functionality.
- Improve monitoring and logging.
- Add production-grade connection management.
- Expand CI/CD automation.

## Project Directory Structure

```text
LLM-Streaming-SSE-WebSockets/
├── sse/
│   └── main.py
├── websocket_app/
│   └── main.py
├── backpressure/
│   └── main.py
├── frontend/
│   └── index.html
├── documentation/
│   ├── Day1-Streaming-Fundamentals.md
│   ├── Day2-SSE-Implementation.md
│   ├── Day3-WebSocket-Implementation.md
│   ├── Day4-Backpressure-Implementation.md
│   └── Day5-Docker-Deployment-and-Final-Report.md
├── screenshots/
│   ├── day1/
│   ├── day2/
│   ├── day3/
│   ├── day4/
│   └── day5/
├── tests/
│   └── test_sse.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

## Final Conclusion

Successfully completed the five-day LLM Streaming project, covering streaming fundamentals, SSE, WebSockets, backpressure, token delivery, Docker deployment, automated testing and CI.

The project provided practical experience in combining backend development, asynchronous programming, real-time communication and DevOps practices.

**Project Status: COMPLETED – ALL FIVE DAYS.**

## GitHub Repository

https://github.com/MarvDev-Arch/LLM-Streaming-SSE-WebSockets