'use strict';

/**
 * toolmiss: measure how often an AI agent misses the right tool.
 *
 * A "tool miss" is any call where the tool an agent used differs from the tool
 * it should have used, including the case where it called no tool at all.
 * Each pair is [expectedTool, calledTool]; use null when no tool was called.
 */

function missRate(pairs) {
  if (!Array.isArray(pairs) || pairs.length === 0) {
    throw new Error('pairs is empty');
  }
  const misses = pairs.filter(([expected, called]) => expected !== called).length;
  return misses / pairs.length;
}

function confusions(pairs) {
  const counts = new Map();
  for (const [expected, called] of pairs) {
    if (expected === called) continue;
    const key = JSON.stringify([expected, called]);
    counts.set(key, (counts.get(key) || 0) + 1);
  }
  return [...counts.entries()]
    .map(([key, count]) => ({ pair: JSON.parse(key), count }))
    .sort((a, b) => b.count - a.count);
}

module.exports = { missRate, confusions };
