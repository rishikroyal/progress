# System Design From Scratch – Part 1
## How the Internet Works (IP, DNS, Client–Server, Request–Response)

> Beginner-friendly notes for someone with zero technical knowledge.

# 1. What is the Internet?

Imagine you live in an apartment. Your apartment connects to a building, the building connects to roads, and those roads connect to different cities.

The Internet works similarly.

The Internet is a global network that connects millions of computers, smartphones, servers, and other devices.

These devices communicate with each other using common rules called **Protocols**.

### Important protocols

| Protocol | Purpose |
|---|---|
| HTTP | Transfers website information |
| HTTPS | Securely transfers website information |
| TCP | Provides reliable communication |
| IP | Addresses and routes data |
| DNS | Converts domain names into IP addresses |

# 2. What is an IP Address?

Imagine sending a parcel to your friend. You need their home address so the delivery person knows where to deliver it.

Computers also need addresses to communicate. These are called **IP Addresses (Internet Protocol Addresses)**.

Example: `142.250.183.14`

An IP address identifies a network interface and helps route information to its destination.

### Types of IP addresses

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
| Assigned by an ISP or network provider | Assigned within a local network |
| Can be reachable from the Internet, subject to network configuration | Not directly routable over the public Internet |

Example:
- Router: Public IP
- Laptop: Private IP such as `192.168.1.10`

**Remember:** IP Address = Network address used to identify an interface and route data.

# 3. What is DNS?

Imagine calling your friend.

You might remember their name but not their phone number. You search their name in your contacts, and your phone finds their number.

DNS works similarly.

**DNS = Domain Name System.**

It translates human-friendly domain names into IP addresses.

Example:

```text
[www.google.com](https://www.google.com) → IP address