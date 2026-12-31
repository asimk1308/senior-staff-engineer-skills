import { bus, index } from './infra';

bus.on('customer.updated', async (event) => {
  await index.put('customers', event.id, { title: event.name, email: event.email });
});
