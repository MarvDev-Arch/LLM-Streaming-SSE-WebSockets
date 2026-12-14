# LLM Streaming: SSE vs WebSockets, Backpressure and Token Delivery

A five-day practical project exploring how Large Language Model (LLM) responses are delivered progressively to users. The project focuses on implementing Server-Sent Events (SSE), WebSockets, token delivery, and backpressure using Python and FastAPI.

## Project Overview

LLM streaming allows users to receive generated responses progressively instead of waiting for the entire response.

This project explores:

- **Server-Sent Events (SSE):** One-way communication from server to client over HTTP.
- **WebSockets:** Two-way communication between clients and servers.
- **Token Delivery:** Progressive delivery of generated text.
- **Backpressure:** Managing data flow when consumers process data slower than producers generate it.
- **Docker:** Containerizing and deploying the application.

## Project Information

| Category | Details |
|---|---|
| Author | Ifeanyi Marvelous Akpati |
| GitHub | MarvDev-Arch |
| Duration | 5 Days |
| Programming Language | Python |
| Framework | FastAPI |
| Server | Uvicorn |
| Containerization | Docker |
| Project Status | Completed |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | API development |
| Uvicorn | Application server |
| SSE | Server-to-client streaming |
| WebSockets | Bidirectional communication |
| Asyncio | Asynchronous programming |
| HTML, CSS, JavaScript | Frontend development |
| Docker | Containerization |
| Git and GitHub | Version control |

## Project Roadmap

| Day | Focus Area | Deliverable | Status |
|---|---|---|---|
| Day 1 | LLM Streaming Fundamentals | Environment setup, FastAPI and simulated token generation | Completed |
| Day 2 | Server-Sent Events | SSE endpoint and frontend integration | Completed |
| Day 3 | WebSockets | WebSocket endpoint and frontend integration | Completed |
| Day 4 | Backpressure and Token Delivery | Producer-consumer implementation and bounded queue | Completed |
| Day 5 | Comparison and Docker | SSE vs WebSockets comparison, Docker deployment and final report | Completed |

# Day 1 – LLM Streaming Fundamentals

**Status: Completed**

### Practical Activities
- Installed Python, FastAPI and Uvicorn.
- Created and activated a Python virtual environment.
- Created a FastAPI application.
- Tested the application using Swagger UI.
- Implemented simulated token generation using Python asyncio.

### Learning Outcomes
- Understood LLM streaming fundamentals.
- Learned the difference between normal and streaming responses.
- Understood tokens, latency and buffering.
- Learned asynchronous programming basics.

# Day 2 – Server-Sent Events (SSE)

**Status: Completed**

### Practical Activities
- Implemented an SSE endpoint using FastAPI.
- Used `StreamingResponse` to deliver data progressively.
- Configured `text/event-stream`.
- Used Python asyncio to simulate token generation.
- Configured CORS.
- Created an HTML frontend.
- Integrated JavaScript `EventSource`.
- Tested streaming successfully in the browser.

### Learning Outcomes
- How SSE delivers data from server to client.
- How FastAPI handles streaming responses.
- How EventSource receives streamed events.
- How asynchronous programming supports progressive delivery.

# Day 3 – WebSocket Implementation

**Status: Completed**

### Practical Activities
- Installed WebSocket dependencies using `uvicorn[standard]`.
- Created a WebSocket endpoint using FastAPI.
- Established client-server communication.
- Used `send_text()` to deliver messages progressively.
- Integrated WebSockets into the HTML frontend.
- Tested real-time message delivery in the browser.

### Learning Outcomes
- How WebSockets support two-way communication.
- How to establish persistent connections.
- How to send messages through WebSockets.
- How to handle connection errors and disconnections.

# Day 4 – Backpressure and Token Delivery

**Status: Completed**

### Practical Activities
- Created a producer-consumer system using Python asyncio.
- Implemented an asynchronous queue.
- Set queue capacity to 3 using `asyncio.Queue(maxsize=3)`.
- Simulated a slow consumer using `asyncio.sleep(1)`.
- Tested token production and consumption.

### Learning Outcomes
- Understanding backpressure.
- How bounded queues control buffering.
- How producer-consumer communication works.
- How to manage token delivery when clients are slow.

# Day 5 – Comparison, Docker and Final Report

**Status: Completed**

### SSE vs WebSockets Comparison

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

### Docker Implementation

The following activities were completed:

- Created a Dockerfile.
- Created `requirements.txt`.
- Built the Docker image `llm-streaming-app:v2`.
- Started the application inside a Docker container.
- Tested the application through the browser.
- Verified the FastAPI Swagger documentation.

### Docker Deployment Scope

The Docker image serves the SSE application only.

To run the WebSocket or backpressure demonstrations, change the Dockerfile CMD to the appropriate application entry point:

- SSE: `sse.main:app`
- WebSocket: `websocket_app.main:app`
- Backpressure: `backpressure.main:app`

Each application can be run independently.

### Docker Security Improvements

Following mentor feedback, the Dockerfile was improved to include:

- A pinned Python base image.
- A dedicated non-root application user.
- A Docker HEALTHCHECK instruction.
- Application execution without root privileges.

### Automated Testing and CI

The project includes:

- Pytest automated tests for the home and SSE endpoints.
- GitHub Actions workflow.
- Dockerfile validation using Hadolint.
- Automated Docker image build.

The local automated tests passed successfully: **2 passed**.

### Learning Outcomes

- Differences between SSE and WebSockets.
- Docker image creation and container deployment.
- Container security and health monitoring.
- Automated testing with Pytest.
- CI automation using GitHub Actions.
- Managing application dependencies.

# Known Limitations

- The Docker image currently serves the SSE application only.
- WebSocket and backpressure demonstrations run independently.
- The backpressure implementation uses simulated tokens rather than a live LLM.
- The WebSocket implementation is a demonstration and does not include production-grade reconnection management.
- The project does not yet include integration with an actual LLM provider.

# Future Improvements

- Integrate a real LLM API for token generation.
- Containerize SSE and WebSocket applications separately.
- Add more automated tests for WebSocket and backpressure functionality.
- Improve monitoring and logging.
- Add production-grade connection management.
- Expand CI/CD automation.

# Project Directory Structure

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

# Final Conclusion

Successfully completed the five-day LLM Streaming project, covering streaming fundamentals, SSE, WebSockets, backpressure, token delivery, Docker deployment, automated testing and CI.

The project provided practical experience in combining backend development, asynchronous programming, real-time communication and DevOps practices.

**Project Status: COMPLETED – ALL FIVE DAYS.**

## GitHub Repository

https://github.com/MarvDev-Arch/LLM-Streaming-SSE-WebSockets










# OBSERVATION ( CORRECTED)


## Measured Backpressure Results

A practical experiment was conducted using an asynchronous queue with a maximum capacity of two tokens.

The producer generated eight tokens, while the consumer processed each token with a delay of 0.8 seconds.

### Backpressure Implementation



### Results

| Measurement | Result |
|---|---:|
| Total execution time | 6.491 seconds |
| Maximum producer wait | 0.816 seconds |
| Average producer wait | 0.508 seconds |
| Queue capacity | 2 tokens |
| Consumer delay | 0.8 seconds |
| Total tokens | 8 |

### Actual Experiment Output



### Observation

The producer initially added tokens without waiting. When the queue became full, it had to wait for the consumer to process existing tokens before adding more.

This confirms that backpressure prevents the producer from overwhelming a slower consumer.

The experiment demonstrates how bounded queues help control token delivery and manage differences in processing speed.

### Automated Test

The project also includes tests for WebSocket streaming, connection closure, and producer blocking when the queue is full.

#### WebSocket and Backpressure Test Code



All five automated tests passed successfully.

#### Successful Test Results

#### backpressure_measure_backpressure py
<img width="1917" height="1077" alt="backpressure_measure_backpressure py" src="https://github.com/user-attachments/assets/4d2eff4d-dafc-4cd9-abf6-817e84d14975" />
backpressure-measurement
<img width="1917" height="1077" alt="backpressure-measurement" src="https://github.com/user-attachments/assets/60e49dfd-a452-4867-b862-4d7409834a5c" />
 test_websocket_and_backpressure py
<img width="1852" height="1077" alt="test_websocket_and_backpressure py img" src="https://github.com/user-attachments/assets/074dce58-0a16-4c4d-b177-2be28ab455c4" />
websocket-backpressure-tests
<img width="1917" height="1077" alt="websocket-backpressure-tests" src="https://github.com/user-attachments/assets/3f36b6ad-e797-4cfd-894a-1e15640b4ac3" />


successful Test Results


# FINAL PROJECT SUMMARY
## LLM Streaming: SSE vs WebSockets, Backpressure and Token Delivery

**Author:** Ifeanyi Marvelous Akpati  
**GitHub:** MarvDev-Arch  
**Project Duration:** 5 Days  
**Category:** Devops Engineer 
**Repository:** https://github.com/MarvDev-Arch/LLM-Streaming-SSE-WebSockets/

## 1. Project Overview

This project focused on understanding how Large Language Model (LLM) responses can be streamed to users instead of waiting for the entire response to be generated.

The project covered three major areas: Server-Sent Events (SSE), WebSockets, and backpressure. It also involved building a streaming application with Python and FastAPI, testing the implementations, and deploying the application using Docker.

The main objective was to understand how streaming works, compare different communication methods, and demonstrate how to manage token delivery when a producer generates data faster than a consumer can process it.

## 2. Activities Completed

### Day 1 – Streaming Fundamentals

- Set up the Python development environment and virtual environment.
- Installed FastAPI and Uvicorn.
- Created the initial streaming application.
- Practised asynchronous programming using `async`, `await`, `yield`, and `asyncio.sleep()`.
- Tested the application using FastAPI Swagger UI.

**What I learned:** How asynchronous programming works and how an application can generate and deliver responses in smaller pieces.

### Day 2 – Server-Sent Events (SSE)

- Implemented an SSE endpoint using FastAPI `StreamingResponse`.
- Used the `text/event-stream` content type.
- Connected the frontend using JavaScript `EventSource`.
- Tested the streaming endpoint through the browser.

**What I learned:** SSE allows a server to continuously send updates to a client over an HTTP connection. It is useful for applications that mainly need server-to-client communication.

### Day 3 – WebSockets

- Created a WebSocket endpoint using FastAPI.
- Implemented streaming responses in smaller pieces.
- Handled client disconnections.
- Added connection closure after the response was completed.
- Tested the WebSocket connection from the frontend.

**What I learned:** WebSockets support two-way communication between a client and server through a persistent connection. They are useful for interactive applications that need communication in both directions.

### Day 4 – Backpressure and Token Delivery

- Implemented an asynchronous producer-consumer model.
- Used `asyncio.Queue` to manage token delivery.
- Set a maximum queue capacity of three tokens in the initial implementation.
- Tested how the producer waits when the consumer is slower.
- Created a separate measurement script to record producer waiting time.

**What I learned:** Backpressure helps control data flow when a producer generates data faster than a consumer can process it. A bounded queue prevents the application from accumulating too many pending tokens.

### Day 5 – Docker, Testing and Final Documentation

- Created a Dockerfile for the application.
- Built the Docker image successfully.
- Ran the application inside a Docker container.
- Tested the application through its local endpoint and Swagger UI.
- Created automated tests for SSE, WebSockets, and backpressure.
- Added a GitHub Actions CI workflow for automated testing, Dockerfile linting, and image building.
- Completed the project comparison and documentation.

**What I learned:** Docker makes it easier to package and run applications consistently, while automated testing helps identify problems before deployment.

## 3. SSE vs WebSockets Comparison

| Feature | SSE | WebSockets |
|---|---|---|
| Communication | Server to client | Two-way |
| Protocol | HTTP | WebSocket |
| Connection | Persistent HTTP stream | Persistent WebSocket connection |
| Frontend API | EventSource | WebSocket |
| Best use | Live updates and streamed responses | Interactive real-time applications |

Both technologies can support streaming, but the appropriate choice depends on the communication requirements of the application.

## 4. Measured Backpressure Results

A practical experiment was conducted using an asynchronous queue with a maximum capacity of two tokens.

The producer generated eight tokens, while the consumer processed each token with a delay of 0.8 seconds.

### Results

| Measurement | Result |
|---|---:|
| Total execution time | 6.491 seconds |
| Maximum producer wait | 0.816 seconds |
| Average producer wait | 0.508 seconds |
| Queue capacity | 2 tokens |
| Consumer delay | 0.8 seconds |
| Total tokens | 8 |

### Observation

The producer initially added tokens without waiting. When the queue became full, it had to wait for the consumer to process existing tokens before adding more.

This confirmed that backpressure prevents a faster producer from overwhelming a slower consumer.

The experiment demonstrated how bounded queues help control token delivery and manage differences in processing speed.

The measurement output was saved in `results/backpressure-measurement.log`.

## 5. Automated Testing Results

Five automated tests were successfully executed.

| Test | Result |
|---|---|
| SSE home endpoint | Passed |
| SSE streaming endpoint | Passed |
| WebSocket streaming | Passed |
| WebSocket connection closure | Passed |
| Producer waits when queue is full | Passed |

**Final result: 5 passed, 1 warning.**

The warning was a Starlette deprecation warning relating to the use of `httpx` with `starlette.testclient`. It did not affect the successful execution of the tests.

## 6. Docker Implementation

The application was containerized using Docker.

The Docker image was built, and a container was started successfully. The application was accessed through its local HTTP endpoint, and the Swagger UI was also tested.

The Dockerfile was improved to include:

- A pinned Python base image.
- A non-root application user.
- A health check.
- Application dependencies.
- The Uvicorn startup command.

The default Docker configuration starts the SSE application. The WebSocket and backpressure implementations remain separate application modules.

## 7. CI/CD Implementation

A GitHub Actions workflow was created under:

`.github/workflows/ci.yml`

The workflow is configured to:

1. Check out the repository.
2. Set up Python.
3. Install project dependencies.
4. Run automated tests using pytest.
5. Lint the Dockerfile using Hadolint.
6. Build the Docker image.

This provides an automated validation process whenever changes are pushed to the main branch or a pull request is created.

The workflow configuration was added to the project; its successful execution should be confirmed in the GitHub Actions tab.

## 8. Key Lessons Learned

During this project, I gained practical knowledge of:

- LLM response streaming.
- Server-Sent Events and WebSockets.
- Python asynchronous programming.
- FastAPI application development.
- Producer-consumer architecture.
- Backpressure and bounded queues.
- Token delivery and processing delays.
- Automated testing with pytest.
- Docker image creation and container deployment.
- GitHub Actions and CI/CD workflow configuration.

## 9. Challenges and Areas for Improvement

Some challenges encountered during the project included configuring WebSocket support, resolving Python dependency issues, managing Docker container startup, and handling Git synchronization.

The project also identified areas for further improvement:

- Add more comprehensive tests for concurrent connections.
- Conduct larger backpressure and load-testing experiments.
- Improve token delivery latency measurements.
- Deploy the WebSocket application as a separate Docker service.
- Resolve the test-client deprecation warning.
- Add monitoring and performance dashboards.

## 10. Conclusion

The five-day project provided practical experience in building and understanding streaming applications using Python and FastAPI.

I successfully implemented SSE and WebSocket streaming, demonstrated backpressure using an asynchronous producer-consumer model, recorded actual producer waiting times, and completed five automated tests.

I also containerized the SSE application with Docker and configured a GitHub Actions workflow for automated validation.

Overall, the project improved my understanding of streaming architecture, asynchronous programming, token delivery, application testing, containerization, and CI/CD.

The completed work provides a foundation for developing more advanced LLM streaming applications and improving their performance in production environments.

