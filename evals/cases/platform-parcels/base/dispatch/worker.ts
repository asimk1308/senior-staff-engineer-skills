import config from "./config.json";
import { consume, publish } from "./bus";
import { insert } from "./db";

type Booked = { id: number; address: string; weight: number };

consume(config.bookedTopic, async (parcel: Booked, attempt: number) => {
  try {
    if (parcel.weight > 30) {
      await insert("manual_queue", { parcelId: parcel.id });
      return;
    }
    const answer = await fetch(`${config.fleetUrl}/assignments`, {
      method: "POST",
      body: JSON.stringify({ parcel: parcel.id, address: parcel.address }),
    });
    if (!answer.ok) throw new Error(`fleet answered ${answer.status}`);
  } catch (error) {
    if (attempt < 3) throw error; // the bus delivers it again
    await publish(config.deadTopic, parcel);
  }
});
