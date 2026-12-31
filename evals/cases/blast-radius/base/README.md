# Shop

Each folder is one service with its own release. They talk through the message bus. The bus also saves every message in the `events` table of the reporting database.

The marketplace feed is in its own repository and subscribes to our order messages too.
