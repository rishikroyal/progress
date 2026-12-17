# System Design From Scratch – Days 1–3

> Beginner-friendly notes for someone with zero technical knowledge.

---

# Day 1: How the Internet Works
## IP, DNS, Client–Server Architecture & Request–Response Cycle

## 1. What is the Internet?

Imagine you live in an apartment. Your apartment connects to a building, the building connects to roads, and those roads connect to different cities.

The Internet works similarly.

The Internet is a global network that connects millions of computers, smartphones, servers, and other devices.

These devices communicate using common rules called **Protocols**.

### Important Protocols

| Protocol | Purpose |
|---|---|
| HTTP | Transfers website information |
| HTTPS | Securely transfers website information |
| TCP | Provides reliable communication |
| IP | Addresses and routes data |
| DNS | Converts domain names into IP addresses |

## 2. What is an IP Address?

Imagine sending a parcel to your friend. You need their home address so the delivery person knows where to deliver it.

Computers also need addresses to communicate. These are called **IP Addresses (Internet Protocol Addresses)**.

Example: `142.250.183.14`

An IP address identifies a network interface and helps route information to its destination.

### Types of IP Addresses

**IPv4**

Example: `192.168.1.10`

- Contains four numerical sections.
- Each section ranges from 0 to 255.
- Uses a 32-bit address format.

**IPv6**

Example: `2001:db8:85a3::8a2e:370:7334`

- Uses hexadecimal notation.
- Uses a 128-bit address format.
- Supports a much larger address space.

### Public IP vs Private IP

Think of an apartment building:

- The building has a main address.
- Each apartment has its own number.

Similarly:

| Public IP | Private IP |
|---|---|
| Used for communication over the public Internet | Used inside local networks |
| Usually assigned by an ISP | Assigned within a local network |
| Can be reachable from the Internet, subject to network configuration | Not directly routable over the public Internet |

Example:
- Router: Public IP.
- Laptop: Private IP such as `192.168.1.10`.

**NAT (Network Address Translation)** allows multiple devices with private IP addresses to share a public IP address.

**Remember:** IP Address = Network address used to identify an interface and route data.

## 3. What is DNS?

Imagine calling your friend.

You might remember their name but not their phone number. You search their name in your contacts, and your phone finds their number.

DNS works similarly.

**DNS = Domain Name System.**

It translates human-friendly domain names into IP addresses.

Example:

```text
www.google.com → IP address
```

Why do we need DNS?

Remembering IP addresses for every website would be difficult.

Instead, we remember names like:

- google.com
- youtube.com
- amazon.com
- github.com

DNS helps find the IP address associated with a domain name.

### How DNS Works

Suppose you enter:

`www.google.com`

1. Your browser checks whether it already knows the IP address.
2. Your operating system may check its DNS cache.
3. If necessary, it asks a DNS resolver.
4. The resolver may contact DNS root, TLD, and authoritative DNS servers.
5. The resolver gets the IP address.
6. The browser can now connect to the server.

DNS results are often cached to avoid repeating the entire lookup process.

**Remember:** DNS = Domain Name to IP Address resolution.

## 4. What is a Client and Server?

**Client:** A device or application that requests a service.

**Server:** A computer or application that provides a service.

Example: Opening Instagram.

- Instagram mobile app = Client.
- Instagram backend = Server.
- Database = Stores user information, posts, comments, etc.

The client asks for information, and the server processes the request and responds.

This architecture is called **Client-Server Architecture**.

## 5. What is a Request and Response?

Communication between a client and server generally follows a request/response model.

Example: You open your Instagram profile.

**Step 1: Request**

Your application sends a request:

"Give me the profile information of user Rishik."

**Step 2: Server receives request**

The backend receives the request and processes it.

**Step 3: Database query**

The backend retrieves the relevant user information from the database.

**Step 4: Response**

The server sends the information back to the client.

**Step 5: Display**

The application displays your profile.

### Simple Architecture

```text
User → Client → Internet → Server → Database

User ← Client ← Internet ← Server ← Database
```

## 6. What are Data Packets?

Information transmitted over a network is carried in smaller units called **Packets**.

Imagine sending a 100-page book.

Instead of sending the entire book as one huge package, you divide it into smaller parcels.

Similarly, network communication breaks data into smaller units.

Each packet contains information such as:

- Source address.
- Destination address.
- Protocol information.
- Payload (actual data).

The receiving system processes the packets and reconstructs the transmitted data where required.

## 7. What Happens When You Enter google.com?

Complete flow:

1. You enter google.com.
2. Browser checks its cache.
3. DNS resolves the domain name to an IP address.
4. Your device establishes a network connection.
5. For HTTPS, a TLS handshake establishes secure communication.
6. Browser sends an HTTP request.
7. Google's server processes the request.
8. Server returns an HTTP response.
9. Browser processes HTML, CSS, JavaScript, images, etc.
10. Website appears on your screen.

### Important Day 1 Terms

| Term | Meaning |
|---|---|
| IP | Network address |
| DNS | Converts domain names into IP addresses |
| Client | Sends requests |
| Server | Processes and responds to requests |
| Packet | Small unit of network data |
| Router | Forwards packets between networks |
| ISP | Internet Service Provider |
| NAT | Translates private and public IP addresses |
| TCP | Reliable, connection-oriented protocol |
| UDP | Connectionless transport protocol |

---

# Day 2: HTTP/HTTPS Basics, Methods, Status Codes & JSON APIs

## 1. What is HTTP?

HTTP stands for **Hypertext Transfer Protocol**.

It is an application-layer protocol used for communication between clients and servers.

Think of HTTP as a common language.

Your browser and a website's server use this language to exchange information.

Example:

You open a website and request your profile.

- Browser sends an HTTP request.
- Server processes the request.
- Server returns an HTTP response.

## 2. What is HTTPS?

HTTPS stands for **Hypertext Transfer Protocol Secure**.

It is HTTP communication protected by TLS (Transport Layer Security).

### HTTP vs HTTPS

| HTTP | HTTPS |
|---|---|
| Does not use TLS encryption | Uses TLS encryption |
| Data is not protected by TLS | Data is protected in transit |
| Usually port 80 | Usually port 443 |
| No TLS authentication | Provides server authentication through TLS |

### What Does Encryption Mean?

Imagine sending your password through an ordinary postcard.

Anyone who can read the postcard may see its contents.

Encryption is like putting the message inside a locked box.

Only someone with the appropriate cryptographic keys can decrypt it.

TLS also provides authentication and integrity protection.

**Remember:** HTTPS = HTTP + TLS security.

## 3. What is an HTTP Request?

An HTTP request is a message sent by a client to a server.

Example:

```http
GET /users/10 HTTP/1.1
Host: example.com
Accept: application/json
```

Explanation:

- GET = HTTP method.
- `/users/10` = Requested resource.
- HTTP/1.1 = HTTP version.
- Host = Website domain.
- Accept = Expected response format.

## 4. What is an HTTP Response?

The server sends a response to the client.

Example:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 10,
    "name": "Rishik",
    "role": "Developer"
}
```

Explanation:

- 200 OK = Request succeeded.
- Content-Type = Response data format.
- JSON object = Actual response data.

## 5. HTTP Methods

HTTP methods describe the action the client wants to perform.

Imagine a user management application.

### GET – Retrieve Information

GET is used to fetch information.

Example:

```http
GET /users
```

Meaning:

"Give me all users."

Another example:

```http
GET /users/10
```

Meaning:

"Give me user number 10."

GET requests should not change the server's intended application state.

### POST – Create Information

POST is commonly used to create a new resource or submit data for processing.

Example:

```http
POST /users
Content-Type: application/json

{
    "name": "Rishik",
    "email": "rishik@example.com"
}
```

Meaning:

"Create a new user with these details."

### PUT – Replace Information

PUT is generally used to replace a resource with the supplied representation.

Example:

```http
PUT /users/10
Content-Type: application/json

{
    "name": "Rishik Royal",
    "email": "rishik@example.com"
}
```

Meaning:

"Replace the user information with these values."

PUT is idempotent: repeating the same request should have the same intended effect as performing it once.

### PATCH – Partially Update Information

PATCH is used to update selected fields.

Example:

```http
PATCH /users/10
Content-Type: application/json

{
    "name": "Rishik Royal"
}
```

Meaning:

"Update only the name."

### DELETE – Remove Information

Example:

```http
DELETE /users/10
```

Meaning:

"Delete user number 10."

### HTTP Methods Summary

| Method | Purpose | Example |
|---|---|---|
| GET | Read | Get users |
| POST | Create | Add user |
| PUT | Replace | Replace user |
| PATCH | Partial update | Update name |
| DELETE | Delete | Remove user |

## 6. What are HTTP Status Codes?

Status codes tell the client what happened when the server processed a request.

### 1xx – Informational

The request is being processed or communication is continuing.

### 2xx – Success

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 202 | Accepted |
| 204 | No Content |

Examples:

- 200: Successfully fetched user information.
- 201: Successfully created a user.
- 202: Request accepted for processing.
- 204: Successfully processed without a response body.

### 3xx – Redirection

| Code | Meaning |
|---|---|
| 301 | Permanently moved |
| 302 | Found / temporary redirect |
| 304 | Not Modified |

Example:

A website redirects you to a new URL.

### 4xx – Client Errors

| Code | Meaning |
|---|---|
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 409 | Conflict |
| 422 | Unprocessable Content |
| 429 | Too Many Requests |

Examples:

- 400: Invalid request data.
- 401: Authentication credentials are missing or invalid.
- 403: You don't have permission.
- 404: Requested user doesn't exist.
- 409: Request conflicts with the current resource state.
- 422: Request content cannot be processed.
- 429: You exceeded the API's rate limit.

### 5xx – Server Errors

| Code | Meaning |
|---|---|
| 500 | Internal Server Error |
| 501 | Not Implemented |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |

Examples:

- 500: Backend encountered an unexpected error.
- 502: Gateway received an invalid response from an upstream server.
- 503: Server is temporarily unavailable.
- 504: Upstream server did not respond within the gateway's timeout.

## 7. What is JSON?

JSON stands for **JavaScript Object Notation**.

It is a lightweight format for exchanging structured data.

Example:

```json
{
    "id": 101,
    "name": "Rishik",
    "age": 23,
    "skills": ["Python", "FastAPI", "SQL"],
    "is_employed": true
}
```

JSON supports:

- Strings
- Numbers
- Booleans
- Arrays
- Objects
- Null

JSON is language-independent.

Python, JavaScript, Java, Go, and other programming languages can work with JSON.

## 8. What is an API?

API stands for **Application Programming Interface**.

An API allows different software applications to communicate with each other through defined rules and interfaces.

Example:

Imagine building a weather application.

You don't need to build your own weather forecasting infrastructure.

Your application can request weather information from a weather API.

Request:

```http
GET /weather?city=Bengaluru
```

Response:

```json
{
    "city": "Bengaluru",
    "temperature": 28,
    "condition": "Cloudy"
}
```

Your application displays the result.

## 9. What is a REST API?

REST stands for **Representational State Transfer**.

It is an architectural style for designing network-based APIs.

Common REST principles include:

1. Client-server separation.
2. Stateless requests.
3. Cacheability where appropriate.
4. A uniform interface.
5. Layered architecture.

Example REST endpoints:

```text
GET     /users
GET     /users/10
POST    /users
PUT     /users/10
PATCH   /users/10
DELETE  /users/10
```

A REST API commonly uses JSON for request and response bodies.

## 10. Practical Example Using Python FastAPI

Create a file named `main.py`.

```python
from fastapi import FastAPI

app = FastAPI()

users = []

@app.get("/users")
def get_users():
    return users

@app.post("/users")
def create_user(user: dict):
    users.append(user)
    return {
        "message": "User created",
        "user": user
    }

@app.get("/")
def home():
    return {"message": "API is working"}
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

Run the application:

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

You can test your API directly using the interactive Swagger UI.

Note: This example stores users in memory. Data disappears when the application restarts.

### Important Day 2 Terms

| Term | Meaning |
|---|---|
| HTTP | Communication protocol |
| HTTPS | HTTP secured with TLS |
| TLS | Encryption, authentication and integrity |
| Request | Message sent by client |
| Response | Message returned by server |
| GET | Retrieve |
| POST | Create or submit |
| PUT | Replace |
| PATCH | Partial update |
| DELETE | Delete |
| Status Code | Indicates request result |
| JSON | Data exchange format |
| API | Interface for software communication |
| REST | API architectural style |

---

# Day 3: What Happens When 10,000 Users Hit Your API?
## Vertical vs Horizontal Scaling

## 1. What Happens When 10,000 Users Access Your Application?

Imagine you build an Instagram-like application.

Initially, only 10 people use your application.

Everything works smoothly.

- Users log in.
- Users upload photos.
- Users view posts.
- Users send messages.

Now imagine your application becomes popular.

Suddenly, 10,000 users try to access it at the same time.

All these users send requests to your backend server.

Your server must:

- Receive incoming requests.
- Authenticate users.
- Process application logic.
- Retrieve information from the database.
- Send responses back to users.

If your server cannot handle all these requests, problems start appearing.

### What Problems Can Happen?

1. Slow response times.
2. API requests taking too long.
3. Server crashes or errors.
4. Database overload.
5. Failed requests.
6. Application becoming unavailable.

This is where **Scalability** becomes important.

## 2. What is Scalability?

Imagine you own a small restaurant.

Initially, 10 customers visit every day.

One chef can prepare food for everyone.

Now imagine 1,000 customers visit simultaneously.

One chef cannot prepare everyone's food quickly.

You need more resources to handle the increased demand.

Software applications work similarly.

**Scalability** is the ability of a system to handle an increase in workload by adding resources.

Example:

- Initially, your API handles 100 requests per second.
- Later, it needs to handle 1,000 requests per second.
- Eventually, it needs to handle 10,000 requests per second.

Your system should be designed to handle this growth.

There are two major scaling approaches:

1. Vertical Scaling.
2. Horizontal Scaling.

## 3. What is Vertical Scaling?

Vertical Scaling is also called **Scaling Up**.

Imagine you have a small delivery truck.

Your business grows, and the truck cannot carry enough packages.

Instead of purchasing another truck, you replace the existing truck with a bigger one.

This is similar to vertical scaling.

In software, vertical scaling means increasing the resources of an existing server.

### What Resources Can We Increase?

- CPU (Processing Power).
- RAM (Memory).
- Storage.
- Processing Capacity.

### Example

Initially, your application runs on:

| Resource | Initial Server |
|---|---|
| CPU | 2 Cores |
| RAM | 4 GB |
| Storage | 50 GB |

As traffic increases, you upgrade it:

| Resource | Upgraded Server |
|---|---|
| CPU | 8 Cores |
| RAM | 32 GB |
| Storage | 500 GB |

Now the same server has more resources to process requests.

### Advantages of Vertical Scaling

1. Easy to implement.
2. No need to manage multiple application servers.
3. Less architectural complexity.
4. Existing application architecture may require fewer changes.

### Disadvantages of Vertical Scaling

1. Hardware has physical limits.
2. High-end servers can become expensive.
3. A single server failure can affect the entire application.
4. Upgrading may require downtime or migration.

**Remember:** Vertical Scaling = Increasing the capacity of one server.

## 4. What is Horizontal Scaling?

Horizontal Scaling is also called **Scaling Out**.

Imagine your delivery business has one truck.

As the business grows, one truck cannot deliver all the packages.

Instead of purchasing a bigger truck, you purchase three additional trucks.

Now four trucks can deliver packages simultaneously.

This is similar to horizontal scaling.

In software, horizontal scaling means adding more servers to handle incoming traffic.

### Initially

```text
             Users
               |
               v
          Application
            Server 1
```

### After Horizontal Scaling

```text
              Users
                |
                v
          +-------------+
          | Load Balancer|
          +-------------+
           /     |     \
          v      v      v
       Server 1 Server 2 Server 3
```

Instead of one server handling all requests, multiple servers share the workload.

### Advantages of Horizontal Scaling

1. Handles more incoming requests.
2. Can improve application availability.
3. New servers can be added as traffic increases.
4. Individual server failures can be handled using healthy instances.

### Disadvantages of Horizontal Scaling

1. More infrastructure complexity.
2. Requires traffic distribution.
3. Requires proper session and shared-state management.
4. Monitoring and deployment become more complex.

**Remember:** Horizontal Scaling = Adding more servers.

## 5. Vertical Scaling vs Horizontal Scaling

| Vertical Scaling | Horizontal Scaling |
|---|---|
| Adds resources to one server | Adds more servers |
| Also called Scale Up | Also called Scale Out |
| Easier to implement | More complex |
| Limited by hardware capacity | Can expand by adding instances |
| Single-server failure can cause downtime | Can provide better fault tolerance |
| Example: 4 GB RAM to 32 GB RAM | Example: 1 server to 4 servers |

## 6. What is a Load Balancer?

Imagine a supermarket with five billing counters.

If every customer goes to the first counter, that counter becomes overloaded.

Instead, a staff member directs customers to different counters.

This helps distribute the workload.

A **Load Balancer** performs a similar job in software applications.

It distributes incoming requests across multiple backend servers.

### Architecture

```text
             10,000 Users
                   |
                   v
             Load Balancer
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Server 1 Server 2 Server 3
```

For example:

- Server 1 receives some requests.
- Server 2 receives some requests.
- Server 3 receives some requests.

This prevents all requests from going to one server.

### Common Load Balancing Algorithms

**1. Round Robin**

Distributes requests one by one across available servers.

```text
Request 1 → Server 1
Request 2 → Server 2
Request 3 → Server 3
Request 4 → Server 1
```

**2. Least Connections**

Sends requests to the server with the fewest active connections.

**3. Weighted Round Robin**

Servers with higher assigned weights receive more requests.

Example:

- Server 1: Weight 5.
- Server 2: Weight 3.
- Server 3: Weight 2.

Server 1 receives a larger share of requests.

## 7. What is a Database Bottleneck?

Adding more application servers does not automatically solve every performance problem.

Imagine you have three application servers.

All three servers communicate with the same database.

```text
             Users
               |
          Load Balancer
           /    |    \
          v     v     v
       Server Server Server
          \     |     /
           \    |    /
            v   v   v
             Database
```

All three application servers send database queries.

If the database cannot process them quickly enough, it becomes a bottleneck.

This is called a **Database Bottleneck**.

### Common Database Problems

1. Too many database connections.
2. Slow SQL queries.
3. Missing database indexes.
4. High CPU usage.
5. Lock contention.
6. Too many simultaneous operations.

### How Can We Solve It?

- Optimize SQL queries.
- Add appropriate indexes.
- Use connection pooling.
- Introduce caching.
- Use read replicas for read-heavy workloads.
- Consider database sharding when necessary.

## 8. What is Caching?

Imagine you visit a restaurant and order the same food every day.

The chef remembers your regular order.

Instead of checking the entire menu every time, the chef can prepare it quickly.

Caching works similarly.

**Caching means temporarily storing frequently accessed data so it can be retrieved faster.**

### Without Caching

Imagine 1,000 users request the same product information.

Every request goes to the database.

```text
User 1 ───┐
User 2 ───┤
User 3 ───┤
          |
          v
       Database
```

The database processes repeated requests.

### With Caching

The first request retrieves information from the database and stores it in the cache.

Subsequent requests can retrieve the same information from the cache.

```text
           Users
              |
              v
           Backend
              |
              v
            Cache
              |
        +-----+------+
        |            |
      Found        Not Found
        |            |
        v            v
     Return       Database
      Data           |
                     v
                Store in Cache
```

A popular caching technology is **Redis**.

### Benefits of Caching

1. Faster responses.
2. Reduced database load.
3. Better application performance.
4. Efficient handling of frequently requested data.

Important: Cached data must be invalidated or updated when the original data changes.

## 9. What is a CDN?

CDN stands for **Content Delivery Network**.

Imagine your main server is located in India.

A user in the United States requests an image.

Without a CDN, the image may need to travel from your main server in India.

With a CDN, the image may already be available from a nearby CDN location.

This reduces the distance data needs to travel.

### What Does a CDN Store?

- Images.
- Videos.
- CSS files.
- JavaScript files.
- Fonts.
- Other static content.

### Examples

- Cloudflare.
- Amazon CloudFront.
- Akamai.

**Remember:** CDN = Delivers content from geographically distributed servers to reduce latency.

## 10. What is Rate Limiting?

Imagine a restaurant allows each customer to place only 10 orders per minute.

This prevents one customer from overwhelming the restaurant.

APIs also use similar restrictions.

**Rate Limiting** controls how many requests a user or client can make within a specific time period.

Example:

```text
Maximum: 100 requests per minute per user.
```

If a user sends 500 requests within one minute, the API can reject requests exceeding the configured limit.

The API may return:

```http
429 Too Many Requests
```

### Why is Rate Limiting Important?

1. Prevents excessive API usage.
2. Protects backend resources.
3. Helps prevent abuse.
4. Provides fair access to APIs.

## 11. What is a Message Queue?

Imagine 10,000 users upload images simultaneously.

Your application needs to process all those images.

If the backend processes every image before responding to the user, requests may take a long time.

Instead, the backend can place image-processing tasks into a queue.

Background workers process those tasks separately.

This is called **Asynchronous Processing**.

### Architecture

```text
             Users
               |
               v
              API
               |
               v
          Message Queue
           /    |    \
          v     v     v
       Worker Worker Worker
          |     |     |
          +-----+-----+
                |
                v
             Database
```

### How It Works

1. User uploads an image.
2. Backend receives the request.
3. Backend stores the image and creates a processing task.
4. Task is added to the message queue.
5. Backend can respond without waiting for all image processing to finish.
6. A background worker picks up the task.
7. Worker processes the image.
8. Result is stored or made available to the application.

### Popular Message Queue Technologies

- RabbitMQ.
- Apache Kafka.
- Amazon SQS.
- Redis-based task queues.

### Benefits

1. Handles background tasks.
2. Separates API processing from heavy operations.
3. Allows workers to scale independently.
4. Helps absorb sudden increases in workload.

## 12. Putting Everything Together

Imagine you are building an application that needs to handle 10,000 users.

A scalable architecture could look like this:

```text
                  10,000 Users
                        |
                        v
                       CDN
                        |
                        v
                  Load Balancer
                        |
             +----------+----------+
             |          |          |
             v          v          v
          Backend    Backend    Backend
          Server 1   Server 2   Server 3
             |          |          |
             +----------+----------+
                        |
                 +------+------+
                 |             |
                 v             v
               Redis        Database
                 |
                 v
             Cached Data

                   Backend
                      |
                      v
                Message Queue
                      |
                      v
              Background Workers
```

### Responsibility of Each Component

| Component | Responsibility |
|---|---|
| CDN | Delivers static content |
| Load Balancer | Distributes incoming traffic |
| Backend Servers | Process API requests |
| Redis | Stores frequently accessed data |
| Database | Stores persistent application data |
| Message Queue | Holds background tasks |
| Workers | Process background tasks |

## 13. Important Interview Questions

**Q1. What is scalability?**

Scalability is the ability of a system to handle increasing workloads by adding resources.

**Q2. What is vertical scaling?**

Increasing the resources of an existing server, such as CPU and RAM.

**Q3. What is horizontal scaling?**

Adding more servers to distribute the workload.

**Q4. What is a load balancer?**

A component that distributes incoming traffic across multiple backend servers.

**Q5. What happens if one application server crashes?**

A properly configured load balancer can detect the unhealthy server and route requests to healthy servers.

**Q6. Why do we use Redis?**

Redis is an in-memory data store commonly used for caching, reducing repeated database queries and improving performance.

**Q7. What is a database bottleneck?**

It occurs when the database cannot process incoming queries quickly enough, slowing down the entire application.

**Q8. What is a CDN?**

A Content Delivery Network serves content through geographically distributed servers to reduce latency.

**Q9. What is rate limiting?**

Rate limiting restricts how many requests a client can make within a specified time period.

**Q10. What is a message queue?**

A message queue stores tasks that can be processed asynchronously by background workers.

**Q11. Does horizontal scaling automatically solve database performance issues?**

No. More application servers can increase database traffic. The database must also be optimized and scaled appropriately.

**Q12. Is horizontal scaling always better than vertical scaling?**

No. Vertical scaling is simpler for smaller applications. Horizontal scaling is useful when traffic, availability, and capacity requirements increase.

## 14. Final Revision

| Concept | Meaning |
|---|---|
| Scalability | Ability to handle increased workload |
| Vertical Scaling | Increase resources of one server |
| Horizontal Scaling | Add more servers |
| Load Balancer | Distribute traffic |
| Database Bottleneck | Database cannot process workload efficiently |
| Caching | Temporarily store frequently accessed data |
| Redis | Popular in-memory data store |
| CDN | Distribute content geographically |
| Rate Limiting | Restrict request frequency |
| Message Queue | Store tasks for asynchronous processing |
| Worker | Executes background tasks |
| Fault Tolerance | Ability to continue operating despite failures |

---

# Practical Learning Plan

Use Python and FastAPI to turn these concepts into practical experience.

1. Build a simple CRUD API.
2. Test requests and responses using Swagger UI or Postman.
3. Run multiple FastAPI instances.
4. Configure Nginx as a load balancer.
5. Add Redis caching.
6. Add a background worker and message queue.
7. Test how your API behaves under increasing traffic.

**Goal:** Understand networking, APIs, multiple servers, caching, load balancing, and background processing instead of simply memorizing definitions.

# System Design From Scratch – Day 4
# Load Balancers & Reverse Proxies
### Why We Don't Expose One Server Directly

---

# 1. The Problem: One Server Handling Everything

Imagine you build a website and deploy it on one server.

Initially, everything works fine.

But what happens when:

- 10,000 users visit simultaneously?
- Your server becomes overloaded?
- Your server crashes?
- Someone sends thousands of unnecessary requests?

Your single server becomes a **Single Point of Failure (SPOF)**.

### What is a Single Point of Failure?

A Single Point of Failure is a component whose failure can bring down the entire system.

For example:

```text
       1000 Users
            |
            v
      One Server
            |
       Server Crashes
            |
            v
      Website Down!
```

**Solution:** Use Reverse Proxies and Load Balancers.

---

# 2. What is a Reverse Proxy?

A Reverse Proxy is a server that sits between users and backend servers.

Instead of users communicating directly with application servers, they communicate with the Reverse Proxy.

```text
       Users
          |
          v
    Reverse Proxy
          |
          v
    Backend Server
          |
          v
       Response
```

### Real-world example

Imagine a restaurant.

- Customers = Users
- Receptionist = Reverse Proxy
- Kitchen = Backend Server

Customers don't enter the kitchen directly.

They tell the receptionist what they need. The receptionist forwards the order to the kitchen and returns the response.

That's how a Reverse Proxy works.

### What does a Reverse Proxy do?

1. Receives incoming HTTP requests.
2. Forwards requests to backend servers.
3. Hides internal server details from users.
4. Can handle HTTPS termination.
5. Can apply security rules and rate limiting.
6. Can cache responses.

### Popular Reverse Proxy Software

- Nginx
- HAProxy
- Caddy
- Apache HTTP Server

---

# 3. What is a Load Balancer?

Imagine your website becomes popular.

Instead of one backend server, you now have three servers.

If all users send requests to Server 1, the other two servers are useless.

A Load Balancer distributes incoming traffic across available backend servers.

```text
             10,000 Users
                   |
                   v
             Load Balancer
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Server 1 Server 2 Server 3
```

Instead of one server handling all requests, multiple servers share the workload.

### Benefits of Load Balancing

1. Better performance.
2. Higher availability.
3. Easier horizontal scaling.
4. Less pressure on individual servers.
5. Can avoid sending traffic to unhealthy servers.

---

# 4. Load Balancing Algorithms

How does a Load Balancer decide which server gets a request?

There are several algorithms.

## A. Round Robin

Distributes requests one by one.

Suppose you have three servers:

| Request | Server |
|---|---|
| Request 1 | Server 1 |
| Request 2 | Server 2 |
| Request 3 | Server 3 |
| Request 4 | Server 1 |
| Request 5 | Server 2 |
| Request 6 | Server 3 |

It keeps repeating.

## B. Least Connections

Sends the next request to the server with the fewest active connections.

Example:

| Server | Active Connections |
|---|---:|
| Server 1 | 50 |
| Server 2 | 12 |
| Server 3 | 30 |

The Load Balancer selects Server 2 because it has the fewest active connections.

## C. IP Hash

Uses the client's IP address to determine which backend server receives the request.

This can help keep a client directed to the same server, although it doesn't guarantee session persistence in every configuration.

### Quick Comparison

| Algorithm | How It Works |
|---|---|
| Round Robin | Distributes requests one by one |
| Least Connections | Selects the least busy server |
| IP Hash | Selects a server based on client IP |

---

# 5. What Happens When a Server Crashes?

Imagine you have three backend servers.

Server 2 suddenly crashes.

Without health checks, the Load Balancer might continue sending requests to Server 2.

Users may receive errors.

### Solution: Health Checks

A Load Balancer periodically checks whether backend servers are healthy.

```text
       Load Balancer
             |
       +-----+-----+
       |     |     |
       v     v     v
    Server 1 Server 2 Server 3
    Healthy  Failed  Healthy
       |       X       |
       +---------------+
          Traffic
```

The Load Balancer stops routing new requests to unhealthy servers until they recover.

### What is a Health Check?

A Health Check is a mechanism used to verify whether a server is working correctly.

For example, the Load Balancer may periodically request:

```http
GET /health
```

A healthy server might return:

```json
{
  "status": "healthy"
}
```

---

# 6. Reverse Proxy vs Load Balancer

This is an important System Design interview question.

| Reverse Proxy | Load Balancer |
|---|---|
| Sits between clients and backend servers | Distributes traffic among backend servers |
| Forwards requests | Chooses which server receives requests |
| Can provide security and caching | Can provide health checks and failover |
| Can work with one or many servers | Typically works with multiple backend targets |

**Important:** These are roles, not necessarily separate products.

Nginx and HAProxy can perform both functions.

---

# 7. Why Don't We Expose One Server Directly?

Let's compare both approaches.

| Direct Server Exposure | Reverse Proxy + Load Balancer |
|---|---|
| Single point of failure | Can route around failed servers |
| Limited capacity | Supports multiple servers |
| Backend details exposed | Internal servers can remain private |
| Difficult to scale | Easier horizontal scaling |
| Limited traffic control | Centralized routing and security |

A Reverse Proxy doesn't magically make a server secure.

You still need authentication, authorization, network controls and secure application code.

---

# 8. How This Works in a Python FastAPI Application

Imagine your application runs on three instances.

```text
                  User
                    |
                    v
               Nginx
              Port 80/443
                    |
          +---------+---------+
          |         |         |
          v         v         v
       FastAPI   FastAPI   FastAPI
       Server 1  Server 2  Server 3
       Port      Port      Port
       8001      8002      8003
```

Users access Nginx.

Nginx forwards requests to your FastAPI instances.

### Example Nginx Configuration

```nginx
upstream fastapi_servers {
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
    server 127.0.0.1:8003;
}

server {
    listen 80;

    location / {
        proxy_pass http://fastapi_servers;
    }
}
```

### Understanding the Configuration

**1. upstream**

```nginx
upstream fastapi_servers {
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
    server 127.0.0.1:8003;
}
```

Defines the group of backend servers.

**2. listen**

```nginx
listen 80;
```

Nginx listens for incoming HTTP requests on port 80.

**3. proxy_pass**

```nginx
proxy_pass http://fastapi_servers;
```

Forwards incoming requests to the configured backend server group.

This is a simplified configuration. Production deployments also need appropriate headers, timeouts, HTTPS, health monitoring and security settings.

---

# 9. Important Terms to Remember

| Term | Meaning |
|---|---|
| Reverse Proxy | Receives requests and forwards them to backend servers |
| Load Balancer | Distributes incoming traffic across servers |
| Backend Server | Server that runs application logic |
| Health Check | Checks whether a server is working |
| Failover | Switching traffic away from a failed server |
| SPOF | Single Point of Failure |
| Round Robin | Distributes requests sequentially |
| Least Connections | Selects the server with the fewest active connections |
| Horizontal Scaling | Adding more servers |
| HTTPS Termination | Handling HTTPS encryption/decryption at a proxy or load balancer |

---

# 10. System Design Interview Questions

### Q1. What is a Load Balancer?

A Load Balancer distributes incoming requests across multiple backend servers to improve availability and performance.

### Q2. What happens if one backend server fails?

Health checks detect the failure, and the Load Balancer stops sending new requests to that server.

### Q3. What is a Reverse Proxy?

A Reverse Proxy receives requests from clients and forwards them to backend servers while hiding internal infrastructure.

### Q4. What is Round Robin?

A load-balancing algorithm that distributes requests sequentially across servers.

### Q5. Can Nginx work as both a Reverse Proxy and Load Balancer?

Yes. Nginx supports both reverse proxying and load balancing.

### Q6. What is the difference between horizontal and vertical scaling?

- Vertical Scaling: Increasing the resources of an existing server.
- Horizontal Scaling: Adding more servers to distribute the workload.

### Q7. Why do we need Health Checks?

To identify unhealthy backend servers and prevent new requests from being sent to them.

---

# 11. Day 4 Revision

Remember these concepts:

1. A single server can become overloaded.
2. A single server can become a Single Point of Failure.
3. A Reverse Proxy sits between users and backend servers.
4. A Load Balancer distributes incoming traffic.
5. Round Robin distributes requests one by one.
6. Least Connections selects the least busy server.
7. IP Hash uses the client's IP address.
8. Health Checks identify unhealthy servers.
9. Nginx can act as both a Reverse Proxy and Load Balancer.
10. Multiple backend servers make horizontal scaling possible.

---

# 12. Practical Learning Task

Imagine you are building an Instagram-like application using FastAPI.

Your application has:

- User registration and login.
- Profile management.
- Post creation.
- Image uploads.
- Comments and likes.

Now imagine 10,000 users access your application simultaneously.

Think about:

1. Why might one FastAPI server struggle?
2. Why would you add multiple FastAPI instances?
3. Where would you place Nginx?
4. How would requests reach the backend servers?
5. What happens if one FastAPI instance crashes?

Try drawing the architecture yourself before moving to the next topic.

---

# Final Takeaway

**Reverse Proxy:** Receives and forwards requests.

**Load Balancer:** Distributes requests across multiple servers.

Together, they help build scalable and highly available applications.

**Day 4 Completed – System Design From Scratch.**

# System Design From Scratch – Day 5
# Clean Code & OOP Basics
### Classes, Objects, Interfaces, and SOLID Principles

> Beginner-friendly notes. Learn how to write code that is easy to understand, maintain, reuse, and extend.

---

# 1. What is Clean Code?

Clean Code means writing code that is:

- Easy to read.
- Easy to understand.
- Easy to modify.
- Easy to debug.
- Easy for another developer to work with.

Imagine two developers write the same program.

**Developer A:**

```python
x = 100
y = 10
z = x * y
print(z)
```

**Developer B:**

```python
product_price = 100
quantity = 10

total_price = product_price * quantity

print(total_price)
```

Both programs produce the same output.

But Developer B's code is easier to understand.

Why?

Because the variable names explain what the values represent.

**Rule:** Write code for humans to understand, not just for computers to execute.

---

# 2. Common Clean Code Practices

## 2.1 Use Meaningful Variable Names

Bad:

```python
a = 25
b = 5
c = a / b
```

Good:

```python
total_distance = 25
travel_time = 5

average_speed = total_distance / travel_time
```

## 2.2 Keep Functions Small

Bad:

```python
def process_user():
    # Validate user
    # Create account
    # Send email
    # Generate token
    # Save database record
    pass
```

This function handles too many responsibilities.

Better:

```python
def validate_user():
    pass

def create_account():
    pass

def send_email():
    pass

def generate_token():
    pass
```

Each function has one clear responsibility.

## 2.3 Avoid Repeating Code

Imagine you calculate GST in five different places.

If the GST rate changes, you must update five places.

Instead, create one reusable function.

```python
def calculate_gst(amount, gst_rate):
    return amount * gst_rate / 100


print(calculate_gst(1000, 18))
print(calculate_gst(2000, 18))
```

This follows the DRY principle.

**DRY = Don't Repeat Yourself.**

## 2.4 Write Useful Comments

Bad:

```python
# Add two numbers
total = a + b
```

The code already explains what it does.

Better:

```python
# Apply a discount before calculating the final invoice.
final_price = price - discount
```

Comments should explain why something happens when the reason isn't obvious.

---

# 3. What is OOP?

OOP stands for **Object-Oriented Programming**.

It is a programming approach where we organize code around objects.

An object represents something with:

1. Data (attributes).
2. Behavior (methods).

### Real-world example: Car

A car has data:

- Brand
- Color
- Speed
- Model

A car has behaviors:

- Start
- Stop
- Accelerate
- Brake

In OOP, we represent these using classes and objects.

---

# 4. What is a Class?

A Class is a blueprint used to create objects.

Think of a house blueprint.

A blueprint describes how a house should be built.

But the blueprint itself is not a physical house.

Similarly, a class describes how an object should look and behave.

### Python Example

```python
class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(self.brand, "is starting")

    def stop(self):
        print(self.brand, "is stopping")
```

Understanding the code:

**1. class Car**

Creates a class named Car.

**2. __init__()**

A special method called when an object is created.

**3. self**

Refers to the current object.

**4. self.brand and self.color**

Store the object's data.

**5. start() and stop()**

Methods that define the object's behavior.

---

# 5. What is an Object?

An Object is an actual instance of a class.

Example:

```python
class Car:

    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(self.brand, "is starting")


car1 = Car("BMW", "Black")
car2 = Car("Audi", "White")

car1.start()
car2.start()
```

Output:

```text
BMW is starting
Audi is starting
```

Here:

- Car = Class
- car1 = Object
- car2 = Object

Both objects use the same class but have different data.

### Class vs Object

| Class | Object |
|---|---|
| Blueprint | Actual instance |
| Defines properties and methods | Contains actual values |
| Created using class keyword | Created by calling the class |
| Example: Car | Example: BMW car |

---

# 6. Four Pillars of OOP

There are four major concepts in Object-Oriented Programming.

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

## 6.1 Encapsulation

Encapsulation means keeping data and the methods that operate on that data together.

It also means controlling how important data is accessed or modified.

### Real-world example: Bank Account

You have money in your bank account.

You shouldn't be able to change your account balance randomly.

Instead, you use operations like deposit and withdraw.

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

Output:

```text
1500
```

Understanding:

- `__balance` uses Python's name-mangling convention.
- `deposit()` controls how money is added.
- `get_balance()` provides controlled access to the balance.

**Why use Encapsulation?**

To protect data from uncontrolled modification and keep related logic together.

Note: Python's double underscore is not strict private access like some other languages; it uses name mangling.

## 6.2 Inheritance

Inheritance allows one class to reuse properties and methods from another class.

### Real-world example

Imagine you have a parent class called Animal.

Different animals can inherit common behavior.

```python
class Animal:

    def eat(self):
        print("Animal is eating")


class Dog(Animal):

    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()
```

Output:

```text
Animal is eating
Dog is barking
```

Here:

- Animal = Parent class.
- Dog = Child class.
- Dog inherits the `eat()` method.

**Why use Inheritance?**

To reuse common functionality instead of writing the same code repeatedly.

## 6.3 Polymorphism

Polymorphism means one interface or method name can have different behaviors depending on the object.

### Real-world example

Different animals make different sounds.

```python
class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


class Cow:

    def sound(self):
        print("Moo")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()
```

Output:

```text
Bark
Meow
Moo
```

The same method name `sound()` behaves differently for different objects.

**Why use Polymorphism?**

It allows different objects to be used through a common interface without writing separate logic for every object type.

## 6.4 Abstraction

Abstraction means hiding unnecessary implementation details and exposing only what the user needs.

### Real-world example: ATM

When you withdraw money:

1. Insert your card.
2. Enter your PIN.
3. Enter the amount.
4. Receive your money.

You don't need to understand the internal banking operations.

The ATM hides the complexity.

### Python Example

Python provides the `abc` module to create abstract classes.

```python
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UpiPayment(Payment):

    def pay(self, amount):
        print("Paid using UPI:", amount)


class CardPayment(Payment):

    def pay(self, amount):
        print("Paid using Card:", amount)


payment = UpiPayment()

payment.pay(500)
```

Output:

```text
Paid using UPI: 500
```

The `Payment` class defines what a payment method must provide.

The individual payment classes define how payment happens.

**Why use Abstraction?**

To hide implementation complexity and expose only essential operations.

---

# 7. What is an Interface?

An Interface describes a set of methods that a class is expected to implement.

Think of a contract.

If a company requires every payment provider to support a `pay()` operation, each provider must implement that operation.

Python doesn't have a dedicated `interface` keyword like Java.

We can use Abstract Base Classes (ABC) to achieve a similar design.

### Example

```python
from abc import ABC, abstractmethod


class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass


class EmailNotification(Notification):

    def send(self, message):
        print("Sending Email:", message)


class SMSNotification(Notification):

    def send(self, message):
        print("Sending SMS:", message)
```

Both classes follow the same contract.

But they implement it differently.

### Why are Interfaces Useful?

Imagine building a notification system.

Today you support Email.

Tomorrow you want to add SMS.

Next month you want to add WhatsApp.

Without a common interface, your code may become difficult to manage.

With a common interface, each notification provider follows the same structure.

---

# 8. What is SOLID?

SOLID is a collection of five software design principles.

These principles help developers write code that is:

- Easier to maintain.
- Easier to extend.
- Easier to test.
- Less tightly coupled.
- More organized.

SOLID stands for:

| Letter | Principle |
|---|---|
| S | Single Responsibility Principle |
| O | Open/Closed Principle |
| L | Liskov Substitution Principle |
| I | Interface Segregation Principle |
| D | Dependency Inversion Principle |

Let's understand each one.

---

# 9. S – Single Responsibility Principle (SRP)

**A class should have one main responsibility.**

Imagine a class called UserManager.

It handles:

- User registration.
- Sending emails.
- Generating reports.
- Saving database records.

This class has too many responsibilities.

If email functionality changes, you may need to modify UserManager.

### Bad Example

```python
class UserManager:

    def register_user(self):
        print("Registering user")

    def send_email(self):
        print("Sending email")

    def generate_report(self):
        print("Generating report")
```

### Better Example

```python
class UserManager:

    def register_user(self):
        print("Registering user")


class EmailService:

    def send_email(self):
        print("Sending email")


class ReportService:

    def generate_report(self):
        print("Generating report")
```

Now each class has a clear responsibility.

**Remember:** One class should have one main reason to change.

---

# 10. O – Open/Closed Principle (OCP)

**Software should be open for extension but closed for modification.**

Meaning:

You should be able to add new functionality without repeatedly changing existing working code.

### Example: Payment System

Bad approach:

```python
class Payment:

    def pay(self, payment_type):

        if payment_type == "UPI":
            print("Paying using UPI")

        elif payment_type == "CARD":
            print("Paying using Card")
```

Whenever you add another payment method, you must modify this class.

### Better Approach

```python
class Payment:

    def pay(self):
        pass


class UpiPayment(Payment):

    def pay(self):
        print("Paying using UPI")


class CardPayment(Payment):

    def pay(self):
        print("Paying using Card")


class WalletPayment(Payment):

    def pay(self):
        print("Paying using Wallet")
```

Now you can add a new payment class without modifying the existing payment implementations.

**Remember:** Add new behavior by extending the system rather than constantly modifying existing code.

---

# 11. L – Liskov Substitution Principle (LSP)

**A child class should be usable wherever its parent class is expected without breaking the program's expected behavior.**

Let's understand with an example.

Imagine a Bird class with a `fly()` method.

```python
class Bird:

    def fly(self):
        print("Bird is flying")
```

Now create a Penguin class that inherits Bird.

```python
class Penguin(Bird):

    def fly(self):
        raise Exception("Penguins cannot fly")
```

Problem:

A penguin cannot perform the behavior promised by the parent class.

This breaks the expected behavior.

### Better Design

```python
class Bird:
    pass


class FlyingBird(Bird):

    def fly(self):
        print("Flying")


class Penguin(Bird):

    def swim(self):
        print("Swimming")
```

Now the class structure matches the actual capabilities of each bird.

**Remember:** Don't force child classes to support behavior they cannot correctly perform.

---

# 12. I – Interface Segregation Principle (ISP)

**Don't force a class to implement methods it doesn't need.**

Imagine an interface for a machine:

```python
class Machine:

    def print_document(self):
        pass

    def scan_document(self):
        pass

    def fax_document(self):
        pass
```

Now imagine a basic printer that can only print.

It shouldn't be forced to implement scanning and faxing.

### Better Approach

Separate the interfaces by responsibility.

```python
class Printer:

    def print_document(self):
        pass


class Scanner:

    def scan_document(self):
        pass


class Fax:

    def fax_document(self):
        pass
```

Now a basic printer only needs to support printing.

A multifunction printer can implement all three capabilities.

**Remember:** Keep interfaces small and focused.

---

# 13. D – Dependency Inversion Principle (DIP)

**High-level modules should not depend directly on low-level implementation details. Both should depend on abstractions.**

This sounds complicated, so let's understand it.

Imagine your application sends notifications.

Your business logic should not be tightly connected to Gmail or SMS implementation.

Instead, it should depend on a common notification interface.

### Example

```python
from abc import ABC, abstractmethod


class NotificationService(ABC):

    @abstractmethod
    def send(self, message):
        pass


class EmailService(NotificationService):

    def send(self, message):
        print("Email sent:", message)


class SMSService(NotificationService):

    def send(self, message):
        print("SMS sent:", message)


class UserManager:

    def __init__(self, notification_service):
        self.notification_service = notification_service

    def register_user(self):
        print("User registered")
        self.notification_service.send("Welcome!")


email = EmailService()

user = UserManager(email)

user.register_user()
```

Output:

```text
User registered
Email sent: Welcome!
```

Now you can replace EmailService with SMSService without changing UserManager.

```python
sms = SMSService()

user = UserManager(sms)

user.register_user()
```

**Remember:** Depend on abstractions, not concrete implementations.

---

# 14. SOLID Principles – Quick Revision

| Principle | Simple Meaning |
|---|---|
| SRP | One class, one main responsibility |
| OCP | Extend functionality without repeatedly modifying existing code |
| LSP | Child classes should work correctly wherever the parent is expected |
| ISP | Don't force classes to implement unnecessary methods |
| DIP | Depend on abstractions instead of concrete implementations |

### Easy way to remember

- S = One responsibility.
- O = Extend, don't constantly modify.
- L = Child should behave correctly.
- I = Small, focused interfaces.
- D = Depend on abstractions.

---

# 15. How OOP and SOLID Help in Real Projects

Imagine you're developing an Instagram-like application.

Your application has:

- User registration.
- Authentication.
- Post creation.
- Image uploads.
- Comments.
- Notifications.

Without proper organization, everything may end up in one large file or class.

A better structure:

```text
instagram_app/
│
├── users/
│   ├── user_service.py
│   ├── user_repository.py
│   └── user_model.py
│
├── posts/
│   ├── post_service.py
│   ├── post_repository.py
│   └── post_model.py
│
├── notifications/
│   ├── email_service.py
│   ├── sms_service.py
│   └── notification_interface.py
│
├── authentication/
│   ├── auth_service.py
│   └── token_service.py
│
└── main.py
```

Each module has a clear responsibility.

Benefits:

1. Easier debugging.
2. Easier testing.
3. Easier collaboration.
4. Easier maintenance.
5. Easier addition of new features.

---

# 16. Important Interview Questions

### Q1. What is OOP?

OOP is a programming paradigm that organizes software around objects containing data and behavior.

### Q2. What is a Class?

A class is a blueprint used to create objects.

### Q3. What is an Object?

An object is an instance of a class.

### Q4. What are the four pillars of OOP?

Encapsulation, Inheritance, Polymorphism, and Abstraction.

### Q5. What is Encapsulation?

Encapsulation combines data and related methods and controls how that data is accessed or modified.

### Q6. What is Inheritance?

Inheritance allows a child class to reuse properties and methods from a parent class.

### Q7. What is Polymorphism?

Polymorphism allows the same method or interface to have different implementations.

### Q8. What is Abstraction?

Abstraction hides implementation details and exposes essential functionality.

### Q9. What is an Interface?

An interface defines a contract that implementing classes are expected to follow.

### Q10. What is SOLID?

SOLID is a set of five design principles that help create maintainable and extensible software.

### Q11. What is the Single Responsibility Principle?

A class should have one main responsibility and one primary reason to change.

### Q12. What is the Open/Closed Principle?

Software should allow new functionality to be added without repeatedly modifying existing code.

### Q13. What is Dependency Injection?

Dependency Injection is a technique where an object receives the dependencies it needs from outside instead of creating them internally.

---

# 17. Practical Exercises

Try these exercises yourself before looking for solutions.

## Exercise 1: Create a Class

Create a class called `Student`.

Requirements:

- Store student name.
- Store student age.
- Create a method called `display_details()`.
- Create two student objects.

## Exercise 2: Understand Inheritance

Create:

- Parent class: Vehicle.
- Child class: Bike.
- Parent method: `start()`.
- Child method: `ride()`.

Create a Bike object and call both methods.

## Exercise 3: Understand Polymorphism

Create three classes:

- Dog.
- Cat.
- Cow.

Each class should have a method called `sound()`.

Call the method using a loop.

## Exercise 4: Understand Abstraction

Create an abstract class called `Payment`.

It should contain an abstract method called `pay()`.

Create two implementations:

- UpiPayment.
- CardPayment.

## Exercise 5: Understand SOLID

Create a notification system that supports:

- Email.
- SMS.
- WhatsApp.

Try designing it using:

- Single Responsibility Principle.
- Open/Closed Principle.
- Dependency Inversion Principle.

---

# 18. Day 5 Final Revision

Before moving to the next topic, make sure you understand:

- [ ] What is Clean Code?
- [ ] What is DRY?
- [ ] What is a Class?
- [ ] What is an Object?
- [ ] What is `self` in Python?
- [ ] What is Encapsulation?
- [ ] What is Inheritance?
- [ ] What is Polymorphism?
- [ ] What is Abstraction?
- [ ] What is an Interface?
- [ ] What are all five SOLID principles?
- [ ] How do OOP and SOLID help in real projects?

---

# Final Takeaway

Clean Code makes code easier to read and maintain.

OOP helps organize code using classes and objects.

SOLID helps design software that is easier to extend, test, and maintain.

**Day 5 Completed – System Design From Scratch.**

# System Design From Scratch – Day 6
# First Baby LLD: Design a Parking Lot
### Breaking a Problem into Classes, Enums & Methods

> Beginner-friendly notes. We'll learn how to convert a real-world problem into classes, objects, relationships, and methods using Python.

---

# 1. What is LLD?

LLD stands for **Low-Level Design**.

It focuses on how we organize and implement the internal structure of a software application.

In simple terms:

- HLD (High-Level Design) = How the overall system is structured.
- LLD (Low-Level Design) = How individual components and classes work internally.

### Example

Imagine you're building an Instagram-like application.

HLD focuses on:
- Frontend.
- Backend.
- Database.
- Load Balancer.
- Cache.
- Services.

LLD focuses on:
- User class.
- Post class.
- Comment class.
- Like class.
- Methods such as `create_post()` and `add_comment()`.

### What does LLD help us understand?

1. How to divide a large problem into smaller components.
2. Which classes are required.
3. What data each class should store.
4. What methods each class should have.
5. How classes communicate with each other.

---

# 2. Understanding the Parking Lot Problem

Imagine you're asked to design software for a parking lot.

A parking lot has:

- Multiple parking floors.
- Multiple parking spots on each floor.
- Different vehicle types.
- Entry gates.
- Exit gates.
- Parking tickets.
- Payment systems.

The application should:

1. Allow vehicles to enter.
2. Find an available parking spot.
3. Assign a spot to the vehicle.
4. Generate a parking ticket.
5. Calculate parking charges.
6. Accept payment.
7. Release the parking spot after exit.

Before writing code, we need to understand the requirements.

---

# 3. Step 1 – Identify the Requirements

First, write down what the system should do.

### Functional Requirements

Functional requirements describe what the application must do.

| Requirement | Description |
|---|---|
| Vehicle Entry | Allow vehicles to enter |
| Spot Allocation | Find an available parking spot |
| Ticket Generation | Generate a ticket for the vehicle |
| Vehicle Exit | Allow vehicles to leave |
| Payment | Calculate and collect parking charges |
| Spot Release | Make the parking spot available again |

### Non-Functional Requirements

Non-functional requirements describe how the system should behave.

Examples:

- The system should be reliable.
- The system should respond quickly.
- Two vehicles should not receive the same parking spot.
- The system should be easy to maintain.
- The system should support additional vehicle types in the future.

**Important:** In LLD interviews, clarify requirements before jumping into code.

---

# 4. Step 2 – Identify the Real-World Entities

Now look at the parking lot problem.

What are the important things involved?

Think about nouns in the problem statement.

- Parking Lot
- Parking Floor
- Parking Spot
- Vehicle
- Ticket
- Payment
- Entry Gate
- Exit Gate

These are potential classes.

### What is a Class?

A class is a blueprint used to create objects.

For example:

```python
class Vehicle:
    pass
```

We can create different vehicle objects from this class.

```python
car1 = Vehicle()
car2 = Vehicle()
bike1 = Vehicle()
```

Each object represents a different vehicle.

---

# 5. Step 3 – Understand Enums

Before designing the classes, let's understand Enums.

An Enum is used when a variable should have a limited set of predefined values.

### Real-world example

A vehicle can have only a few supported types:

- Car
- Bike
- Truck

Instead of using random strings everywhere, we define an Enum.

### Python Example

```python
from enum import Enum


class VehicleType(Enum):
    BIKE = "bike"
    CAR = "car"
    TRUCK = "truck"
```

Now we can use:

```python
vehicle_type = VehicleType.CAR

print(vehicle_type)
print(vehicle_type.value)
```

Output:

```text
VehicleType.CAR
car
```

### Why use Enums?

Without Enums:

```python
vehicle_type = "car"
vehicle_type = "Car"
vehicle_type = "CAR"
```

These different strings may create inconsistencies.

With Enums:

```python
vehicle_type = VehicleType.CAR
```

We use a consistent predefined value.

### Enums required for our Parking Lot

```python
from enum import Enum


class VehicleType(Enum):
    BIKE = "bike"
    CAR = "car"
    TRUCK = "truck"


class SpotType(Enum):
    BIKE = "bike"
    CAR = "car"
    LARGE = "large"


class TicketStatus(Enum):
    ACTIVE = "active"
    PAID = "paid"
    CLOSED = "closed"


class PaymentStatus(Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"
```

---

# 6. Step 4 – Identify Classes, Attributes and Methods

Every class generally contains:

**Attributes:** Data stored inside the object.

**Methods:** Actions the object can perform.

Let's design our parking lot.

## Class 1: Vehicle

A vehicle represents a car, bike, or truck.

### Attributes

- License plate.
- Vehicle type.

### Methods

- Get vehicle details.

```python
class Vehicle:

    def __init__(self, license_plate, vehicle_type):
        self.license_plate = license_plate
        self.vehicle_type = vehicle_type

    def get_details(self):
        return {
            "license_plate": self.license_plate,
            "vehicle_type": self.vehicle_type.value
        }
```

Create a vehicle:

```python
car = Vehicle("KA01AB1234", VehicleType.CAR)

print(car.get_details())
```

Output:

```text
{'license_plate': 'KA01AB1234', 'vehicle_type': 'car'}
```

## Class 2: ParkingSpot

Represents an individual parking spot.

### Attributes

- Spot ID.
- Spot type.
- Availability.
- Parked vehicle.

### Methods

- Check availability.
- Park a vehicle.
- Remove a vehicle.

```python
class ParkingSpot:

    def __init__(self, spot_id, spot_type):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.vehicle = None

    def is_available(self):
        return self.vehicle is None

    def park_vehicle(self, vehicle):
        if self.is_available():
            self.vehicle = vehicle
            return True

        return False

    def remove_vehicle(self):
        vehicle = self.vehicle
        self.vehicle = None
        return vehicle
```

Example:

```python
spot = ParkingSpot(1, SpotType.CAR)

print(spot.is_available())

spot.park_vehicle(car)

print(spot.is_available())
```

Output:

```text
True
False
```

The spot was available initially.

After parking the car, it became unavailable.

## Class 3: ParkingFloor

A parking lot can contain multiple floors.

Each floor can contain multiple parking spots.

### Attributes

- Floor ID.
- List of parking spots.

### Methods

- Add parking spot.
- Find available spot.
- Get floor details.

```python
class ParkingFloor:

    def __init__(self, floor_id):
        self.floor_id = floor_id
        self.spots = []

    def add_spot(self, spot):
        self.spots.append(spot)

    def find_available_spot(self, spot_type):

        for spot in self.spots:

            if spot.is_available() and spot.spot_type == spot_type:
                return spot

        return None
```

Example:

```python
floor1 = ParkingFloor(1)

floor1.add_spot(ParkingSpot(101, SpotType.CAR))
floor1.add_spot(ParkingSpot(102, SpotType.BIKE))

available_spot = floor1.find_available_spot(SpotType.CAR)

print(available_spot.spot_id)
```

Output:

```text
101
```

## Class 4: ParkingTicket

Whenever a vehicle enters, the system generates a ticket.

### Attributes

- Ticket ID.
- Vehicle.
- Parking spot.
- Entry time.
- Ticket status.

### Methods

- Get ticket details.
- Calculate parking duration.

```python
from datetime import datetime


class ParkingTicket:

    def __init__(self, ticket_id, vehicle, spot):
        self.ticket_id = ticket_id
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = datetime.now()
        self.status = TicketStatus.ACTIVE

    def get_details(self):
        return {
            "ticket_id": self.ticket_id,
            "license_plate": self.vehicle.license_plate,
            "spot_id": self.spot.spot_id,
            "status": self.status.value
        }
```

## Class 5: Payment

Represents the payment made by a vehicle owner.

### Attributes

- Payment ID.
- Amount.
- Payment status.

### Methods

- Process payment.
- Check payment status.

```python
class Payment:

    def __init__(self, payment_id, amount):
        self.payment_id = payment_id
        self.amount = amount
        self.status = PaymentStatus.PENDING

    def process_payment(self):
        self.status = PaymentStatus.SUCCESS
        return True
```

This is a simplified payment simulation, not a real payment gateway integration.

---

# 7. Step 5 – Understand Relationships Between Classes

This is one of the most important parts of LLD.

Classes don't work independently.

They communicate with each other.

Let's understand the relationships.

### Parking Lot Structure

```text
ParkingLot
    |
    |---- ParkingFloor 1
    |          |
    |          |---- ParkingSpot 101
    |          |---- ParkingSpot 102
    |
    |---- ParkingFloor 2
               |
               |---- ParkingSpot 201
               |---- ParkingSpot 202
```

### Relationship 1: ParkingLot HAS ParkingFloors

A Parking Lot contains multiple floors.

### Relationship 2: ParkingFloor HAS ParkingSpots

Each floor contains multiple parking spots.

### Relationship 3: ParkingSpot HAS a Vehicle

A parking spot can hold one vehicle at a time.

### Relationship 4: ParkingTicket HAS a Vehicle and ParkingSpot

A ticket records which vehicle occupies which spot.

### Relationship 5: Payment belongs to a Parking Session

Payment settles the parking charges for a particular parking session.

---

# 8. Step 6 – Design the Main ParkingLot Class

Now we have most of our individual classes.

But who coordinates everything?

We need a main class called `ParkingLot`.

Its responsibility is to coordinate:

- Parking floors.
- Vehicle entry.
- Spot allocation.
- Ticket generation.
- Vehicle exit.
- Payment.

```python
class ParkingLot:

    def __init__(self):
        self.floors = []
        self.tickets = []

    def add_floor(self, floor):
        self.floors.append(floor)

    def park_vehicle(self, vehicle):

        for floor in self.floors:

            spot_type = self.get_spot_type(vehicle.vehicle_type)

            spot = floor.find_available_spot(spot_type)

            if spot:
                spot.park_vehicle(vehicle)

                ticket = ParkingTicket(
                    len(self.tickets) + 1,
                    vehicle,
                    spot
                )

                self.tickets.append(ticket)

                return ticket

        return None

    def get_spot_type(self, vehicle_type):

        if vehicle_type == VehicleType.BIKE:
            return SpotType.BIKE

        elif vehicle_type == VehicleType.CAR:
            return SpotType.CAR

        elif vehicle_type == VehicleType.TRUCK:
            return SpotType.LARGE

        return None
```

This class coordinates the parking operation.

---

# 9. Step 7 – Understand the Complete Parking Flow

Let's understand what happens when a car enters the parking lot.

### Vehicle Entry

```text
          Car Enters
               |
               v
       Identify Vehicle Type
               |
               v
       Find Available Spot
               |
          +----+----+
          |         |
       Available   Not Available
          |         |
          v         v
      Allocate    Try Another
        Spot         Spot
          |
          v
     Generate Ticket
          |
          v
       Car Parked
```

### Vehicle Exit

```text
        Vehicle Requests Exit
                 |
                 v
          Find Active Ticket
                 |
                 v
         Calculate Duration
                 |
                 v
          Calculate Charges
                 |
                 v
             Payment
                 |
                 v
         Mark Ticket Paid
                 |
                 v
          Release Spot
                 |
                 v
           Vehicle Exits
```

---

# 10. Step 8 – Parking Fee Calculation

Suppose the parking charges are:

| Vehicle | Price per hour |
|---|---:|
| Bike | ₹10 |
| Car | ₹20 |
| Truck | ₹40 |

We can create a fee calculator.

```python
from datetime import datetime
import math


class FeeCalculator:

    RATES = {
        VehicleType.BIKE: 10,
        VehicleType.CAR: 20,
        VehicleType.TRUCK: 40
    }

    def calculate_fee(self, vehicle_type, entry_time, exit_time):

        duration = exit_time - entry_time

        hours = math.ceil(duration.total_seconds() / 3600)

        hours = max(1, hours)

        rate = self.RATES[vehicle_type]

        return hours * rate
```

Example:

```python
entry_time = datetime(2026, 12, 17, 10, 0)
exit_time = datetime(2026, 12, 17, 12, 30)

calculator = FeeCalculator()

fee = calculator.calculate_fee(
    VehicleType.CAR,
    entry_time,
    exit_time
)

print(fee)
```

Output:

```text
60
```

Explanation:

- Entry: 10:00 AM.
- Exit: 12:30 PM.
- Duration: 2.5 hours.
- Rounded billing duration: 3 hours.
- Car rate: ₹20/hour.
- Total: ₹60.

This is a sample pricing policy. Real parking systems may use different billing rules.

---

# 11. Step 9 – Complete Class Diagram

A Class Diagram visually represents classes and their relationships.

```text
+----------------------+
|      ParkingLot      |
+----------------------+
| - floors             |
| - tickets            |
+----------------------+
| + add_floor()        |
| + park_vehicle()     |
+----------------------+
           |
           | contains
           v
+----------------------+
|     ParkingFloor     |
+----------------------+
| - floor_id           |
| - spots              |
+----------------------+
| + add_spot()         |
| + find_available()   |
+----------------------+
           |
           | contains
           v
+----------------------+
|      ParkingSpot     |
+----------------------+
| - spot_id            |
| - spot_type          |
| - vehicle            |
+----------------------+
| + is_available()     |
| + park_vehicle()     |
| + remove_vehicle()   |
+----------------------+

+----------------------+
|       Vehicle        |
+----------------------+
| - license_plate      |
| - vehicle_type       |
+----------------------+
| + get_details()      |
+----------------------+

+----------------------+
|    ParkingTicket     |
+----------------------+
| - ticket_id          |
| - vehicle            |
| - spot               |
| - entry_time         |
| - status             |
+----------------------+
| + get_details()      |
+----------------------+

+----------------------+
|        Payment       |
+----------------------+
| - payment_id         |
| - amount             |
| - status             |
+----------------------+
| + process_payment()  |
+----------------------+
```

---

# 12. Step 10 – Important LLD Concepts Used Here

Let's connect our Parking Lot design with Day 5 concepts.

| Concept | Where We Use It |
|---|---|
| Class | Vehicle, ParkingSpot, ParkingFloor |
| Object | Individual car, floor, and parking spot |
| Encapsulation | ParkingSpot controls vehicle allocation |
| Abstraction | Fee calculation and payment interfaces |
| Enum | VehicleType, SpotType, TicketStatus |
| Composition | ParkingLot contains floors; floors contain spots |
| Single Responsibility | Separate fee calculator, payment, and vehicle classes |

### Why separate FeeCalculator from ParkingLot?

Because calculating fees and managing parking spots are different responsibilities.

If pricing rules change, we shouldn't need to rewrite the entire ParkingLot class.

This follows the Single Responsibility Principle.

---

# 13. Important Improvements for Production-Level Design

Our current design is intentionally simple.

A real parking lot system would need additional considerations.

### 1. Prevent Double Allocation

Two vehicles should never receive the same parking spot.

We need safe allocation using database transactions or appropriate locking when multiple requests happen simultaneously.

### 2. Ticket Management

We should store tickets in a database.

A ticket should have a unique ID and a reliable status.

### 3. Payment Gateway

Instead of marking every payment successful automatically, integrate an actual payment provider.

### 4. Multiple Entry and Exit Gates

Different gates may handle requests simultaneously.

The system must coordinate them safely.

### 5. Spot Allocation Strategy

We could support:

- Nearest available spot.
- First available spot.
- Vehicle-specific spot allocation.
- Accessible parking spots.

### 6. Database Persistence

Possible database tables:

```text
Vehicles
--------
vehicle_id
license_plate
vehicle_type

ParkingFloors
-------------
floor_id

ParkingSpots
------------
spot_id
floor_id
spot_type
is_occupied

ParkingTickets
--------------
ticket_id
vehicle_id
spot_id
entry_time
exit_time
status

Payments
--------
payment_id
ticket_id
amount
payment_status
```

---

# 14. Common LLD Interview Questions

### Q1. What is LLD?

LLD is the process of designing the internal structure of a software application, including classes, methods, objects, and their relationships.

### Q2. What is the difference between HLD and LLD?

HLD focuses on overall architecture and components.

LLD focuses on internal implementation details such as classes, methods, and relationships.

### Q3. Why do we use Enums?

Enums define a fixed set of predefined values and prevent inconsistent values.

### Q4. Why do we use a separate ParkingSpot class?

Because each parking spot has its own identity, type, availability, and allocated vehicle.

### Q5. Why do we need a ParkingTicket?

It records the parking session, including vehicle, allocated spot, entry time, and ticket status.

### Q6. Why do we use a FeeCalculator class?

To separate pricing logic from parking management.

### Q7. What is Composition?

Composition is a relationship where one object contains other objects as part of its structure.

Example: A ParkingLot contains ParkingFloor objects.

### Q8. How do you prevent two vehicles from getting the same spot?

Use atomic allocation with database transactions or locks so only one request can reserve a spot at a time.

### Q9. How would you add Electric Vehicle charging?

Introduce charging-specific spot capabilities and charging functionality without unnecessarily modifying existing vehicle and parking logic.

---

# 15. Practical Exercises

Try these exercises yourself.

## Exercise 1: Add a Motorcycle

Create a Motorcycle object using the Vehicle class.

Requirements:

- License plate.
- Vehicle type.
- Display vehicle details.

## Exercise 2: Add a New Parking Floor

Create two floors.

Add three parking spots to each floor.

Find an available car spot.

## Exercise 3: Add Parking Exit

Create a method that:

1. Accepts a ticket.
2. Calculates parking charges.
3. Processes payment.
4. Releases the parking spot.
5. Updates ticket status.

## Exercise 4: Add Electric Vehicle Parking

Introduce:

```python
class SpotType(Enum):
    BIKE = "bike"
    CAR = "car"
    LARGE = "large"
    ELECTRIC = "electric"
```

Think about how you would support EV charging.

## Exercise 5: Think Like an LLD Engineer

Your parking lot now has:

- 3 floors.
- 100 parking spots.
- 2 entry gates.
- 2 exit gates.
- 500 vehicles arriving simultaneously.

Think about:

1. How do you prevent double allocation?
2. How do you find spots quickly?
3. How do you manage tickets?
4. How do you process payments?
5. How do you handle a failed payment?

---

# 16. Day 6 Revision Checklist

- [ ] Understand what LLD means.
- [ ] Understand functional and non-functional requirements.
- [ ] Identify classes from a problem statement.
- [ ] Understand attributes and methods.
- [ ] Understand Enums.
- [ ] Create classes and objects in Python.
- [ ] Understand relationships between classes.
- [ ] Understand composition.
- [ ] Understand the ParkingLot workflow.
- [ ] Understand parking fee calculation.
- [ ] Connect LLD with SOLID principles.
- [ ] Understand basic concurrency problems.

---

# Final Takeaway

When you receive an LLD problem, don't immediately start coding.

Follow this sequence:

1. Understand the requirements.
2. Identify the entities.
3. Identify the classes.
4. Define Enums.
5. Define attributes and methods.
6. Establish relationships between classes.
7. Draw a class diagram.
8. Implement the design.
9. Test the design with different scenarios.
10. Think about scalability, concurrency, and future extensions.

**Day 6 Completed – First Baby LLD: Parking Lot.**