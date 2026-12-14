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