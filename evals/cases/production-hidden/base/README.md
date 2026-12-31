# Checkout service

Takes the basket, holds the stock, charges the card and creates the order.

- Runs on the shared platform. `platform/defaults.yaml` applies to every service, and `checkout/service.yaml` changes it.
- The edge gateway in front of it is set up in `infra/gateway.yaml`.
- Launch notes are in `docs/launch.md`.
