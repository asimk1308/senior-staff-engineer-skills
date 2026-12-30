export interface Event { id: string; payload: string }

export interface Gateway {
  /** Rejects on timeout. Drops repeats that carry the same idempotency key. */
  post(url: string, body: string, idempotencyKey: string): Promise<void>;
}

export async function send(gateway: Gateway, url: string, event: Event): Promise<void> {
  await gateway.post(url, event.payload, event.id);
}
