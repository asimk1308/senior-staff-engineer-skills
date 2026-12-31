const bus = require('./bus');
const warehouse = require('./warehouse');
const columns = require('./columns.json');

bus.subscribe('order.*', async (topic, event) => {
  const row = { topic };
  for (const [column, field] of Object.entries(columns)) {
    row[column] = event[field] ?? null;
  }
  await warehouse.insert('order_facts', row);
});
