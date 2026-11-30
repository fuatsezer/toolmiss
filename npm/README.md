# toolmiss

Measure how often an AI agent misses the right tool.

A **tool miss** is any call where the tool an agent used differs from the tool it should have used, including the case where it called no tool at all.

> Status: early development. The API is small and will change.

## Install

```bash
npm install toolmiss
```

## Usage

```js
const { missRate, confusions } = require('toolmiss');

// [expectedTool, calledTool]; null means the agent called no tool
const pairs = [
  ['search_orders', 'search_orders'],
  ['search_orders', 'list_orders'],
  ['get_invoice', null],
  ['list_orders', 'list_orders'],
];

missRate(pairs);   // 0.5
confusions(pairs); // [{ pair: ['search_orders', 'list_orders'], count: 1 }, { pair: ['get_invoice', null], count: 1 }]
```

## License

Apache-2.0
