# Ticket service

Reads `payment.completed` messages, reserves the seats and emails the tickets. It runs on the shared platform, which applies `platform/defaults.yaml` to every service. Settings in `tickets/service.yaml` win over the defaults.
