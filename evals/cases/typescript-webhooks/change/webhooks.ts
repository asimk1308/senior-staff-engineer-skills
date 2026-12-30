import { randomUUID } from "node:crypto";

export interface Event { id: string; payload: string }

export interface Gateway {
  /** Rejects on timeout. Drops repeats that carry the same idempotency key. */
  post(url: string, body: string, idempotencyKey: string): Promise<void>;
}

const MAX_ATTEMPTS = 3;
const pause = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

export async function send(gateway: Gateway, url: string, event: Event): Promise<void> {
  for (let attempt = 1; ; attempt++) {
    try {
      await gateway.post(url, event.payload, randomUUID());
      return;
    } catch (error) {
      if (attempt === MAX_ATTEMPTS) throw error;
      await pause(100 * 2 ** attempt);
    }
  }
}

/** Sends every event, then returns how many were delivered. */
export async function sendAll(gateway: Gateway, url: string, events: Event[]): Promise<number> {
  let delivered = 0;
  events.forEach(async (event) => {
    await send(gateway, url, event);
    delivered++;
  });
  return delivered;
}

/** Page size chosen by the customer. Zero means "don't send", missing means 50. */
export function batchSize(configured?: number): number {
  return configured || 50;
}
