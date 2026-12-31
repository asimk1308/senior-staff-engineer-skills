# How Spring PetClinic Microservices works

An example of what `flow-explainer` writes, made by following the skill on [spring-petclinic-microservices](https://github.com/spring-petclinic/spring-petclinic-microservices). Written by reading the code. The system was not run. Unlabelled claims are confirmed in the code.

Short paths: `gateway` is `spring-petclinic-api-gateway/src/main`, and `customers`, `visits`, `vets` and `genai` are the matching services. Only file names are shown.

**Scope:** one repo that holds every service. Read partly: see the last lines for what was left out.

# Functional

## In one minute
Staff of a vet clinic look up pet owners, record visits, and can ask a chat assistant to do some of it. A browser app talks to one gateway, which passes work to four small services.

Know these first:
- The owner page still loads when the visits service is down. It shows no visits and no warning.
- Everyone who uses the chat shares one conversation memory.
- The chat's knowledge of vets comes from a file shipped with the service, not from the vets service.

## What people can do
I found no login or roles in the code, so these apply to anyone who can reach the gateway.

| Can do | Main rules | Flow |
|---|---|---|
| See an owner with pets and visits | Owner id must be 1 or more `OwnerResource.java:68` | Open an owner's page |
| Add a visit to a pet | Description up to 8,192 characters `Visit.java:44` | Add a visit |
| Ask the assistant to list owners or vets, or add an owner or pet | Owner needs name, address, city and phone `PetclinicTools.java:76` | Ask the assistant |

## Major flows
**Open an owner's page.** Staff open an owner and see their details, their pets and each pet's past visits on one page. If visits can't be loaded, the page still opens and looks as if there were none.

**Add a visit.** Staff pick a pet, enter a date and a note, and the visit is saved to its history. When saving is retried after an error, nothing checks for a duplicate.

**Ask the assistant.** A user types a question. The assistant answers, and can add an owner or a pet for them. When it fails, the user gets a polite sentence in place of an answer, and may not notice that something broke.

# Technical

## The parts

```mermaid
flowchart LR
  B[Browser app] --> G[API gateway]
  G --> C[Customers] --> CD[(owners, pets)]
  G --> V[Visits] --> VD[(visits)]
  G --> T[Vets] --> TD[(vets)]
  G --> A[GenAI chat]
  A --> C
  A --> L[LLM provider]
```

The gateway also serves the browser app and joins owner and visit data. Each other service owns the data next to it.

## Flow: Open an owner's page

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant G as Gateway
  participant C as Customers
  participant V as Visits
  B->>G: GET /api/gateway/owners/{id}
  G->>C: GET /owners/{id}
  C-->>G: owner and pets
  G->>V: GET /pets/visits?petId=1,2
  V-->>G: visits
  G-->>B: owner with visits inside each pet
```

1. The page asks the gateway, not the services. `OwnerDetailsPage.js:13`
2. The gateway asks Customers for the owner. `CustomersServiceClient.java:37`
3. Customers returns the owner with pets. `OwnerResource.java:68`
4. The gateway sends all pet ids in one call to Visits. `VisitsServiceClient.java:45`
5. Visits returns every visit for those pets. `VisitResource.java:72`
6. The gateway puts each visit under its pet. `ApiGatewayController.java:72`

**Data changed:** none.

**If it fails:**
- Visits is down, or takes longer than 10 seconds `ApiGatewayApplication.java:81`: the page loads with an empty visit list `ApiGatewayController.java:61`. The user can't tell "no visits" from "visits unavailable".
- Customers is down: this code has no fallback for it `ApiGatewayController.java:56`, so the page shows a load error `OwnerDetailsPage.js:27` (inferred, not run).

**Start reading at:** `ApiGatewayController.java:54`

## Flow: Add a visit

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant G as Gateway
  participant V as Visits
  participant D as visits table
  B->>G: POST /api/visit/owners/{o}/pets/{p}/visits
  G->>V: POST /owners/{o}/pets/{p}/visits
  V->>D: insert
  V-->>B: 201 with the visit
```

1. The form posts the date and description. `VisitsPage.js:35`
2. The gateway removes `/api/visit` and passes it on. `application.yml:34`
3. Visits takes the pet id from the address, then saves. `VisitResource.java:62`
4. The page returns to the owner's details. `VisitsPage.js:42`

**Data changed:** one new row in `visits`, owned by Visits.

**If it fails:**
- Visits answers 503: the gateway tries the POST once more `application.yml:19`. I found no duplicate check in Visits.
- The pet doesn't exist: Visits doesn't ask Customers `VisitResource.java:58`. The MySQL table refuses the row through a foreign key `mysql/schema.sql:10`. The HSQLDB table has no such key `hsqldb/schema.sql:3`, so it accepts it.

**Start reading at:** `VisitResource.java:56`

## Flow: Ask the assistant

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant G as Gateway
  participant A as GenAI chat
  participant L as LLM provider
  participant C as Customers
  B->>G: POST /api/genai/chatclient
  G->>A: POST /chatclient
  A->>L: question, chat memory, tool list
  L-->>A: use a tool
  A->>C: GET or POST /owners, POST /owners/{id}/pets
  A-->>B: answer text
```

1. The chat box sends the question. `ChatBox.js:47`
2. The gateway removes `/api/genai` and passes it on. `application.yml:46`
3. The service adds recent messages and calls the LLM. `PetclinicChatClient.java:62`
4. The LLM picks one of four tools: list owners, add owner, list vets, add pet. `PetclinicTools.java:38`
5. Owner and pet tools call Customers. `AIDataProvider.java:80` Vets come from the bundled file instead. `VectorStoreController.java:60`
6. The answer goes back as text. `PetclinicChatClient.java:67`

**Rule worth knowing:** the conversation id is the fixed word "default" `PetclinicChatClient.java:65`, so one user's messages become context for the next user's answer.

**Data changed:** possibly a new owner or pet, owned by Customers.

**If it fails:** any error becomes a polite sentence returned as a normal answer `PetclinicChatClient.java:70`. It is logged, but monitoring that watches only for error statuses won't see it.

**Start reading at:** `PetclinicChatClient.java:57`

## Links between parts

| From | To | How | Sending line | Receiving line | Status |
|---|---|---|---|---|---|
| Gateway | Customers | `GET /owners/{id}` | `CustomersServiceClient.java:37` | `OwnerResource.java:67` | Confirmed |
| Gateway | Visits | `GET /pets/visits` | `VisitsServiceClient.java:45` | `VisitResource.java:72` | Confirmed |
| Browser | Visits, through the gateway | `POST .../visits` | `VisitsPage.js:35` | `VisitResource.java:56` | Confirmed |
| Browser | Vets, through the gateway | `GET /vets` | `VetsPage.js:10` | `VetResource.java:44` | Confirmed |
| Browser | GenAI, through the gateway | `POST /chatclient` | `ChatBox.js:47` | `PetclinicChatClient.java:57` | Confirmed |
| GenAI | Customers | `GET /owners` | `AIDataProvider.java:43` | `OwnerResource.java:75` | Confirmed |
| GenAI | Customers | `POST /owners` | `AIDataProvider.java:80` | `OwnerResource.java:57` | Confirmed |
| GenAI | Customers | `POST /owners/{id}/pets` | `AIDataProvider.java:71` | `PetResource.java:59` | Confirmed |
| GenAI | Vets | `GET /vets` | `VectorStoreController.java:71` | `VetResource.java:44` | **Not reached:** runs only if `vectorstore.json` is missing `VectorStoreController.java:56`, and it ships with the service |

# Not clear from the code
- Is the shared chat memory a demo shortcut or a mistake? Ask the GenAI service's owner.
- How is `vectorstore.json` refreshed when vets change? Ask the same person.
- The assistant is told it helps with visits `PetclinicChatClient.java:38`, but has no tool for them. Is one planned?

Links: 8 confirmed, 1 not reached. Not read: deployment charts, monitoring, config server, and tests.

Read on 2026-12-30 at commit `0c39b29`.
