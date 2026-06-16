Reflective RL Research Agent

An autonomous research agent that plans multi-step tasks, selects tools dynamically, detects hallucinated claims, and revises its own answers using reinforcement learning.

Overview

Large language models often generate fluent but factually incorrect answers. Most systems handle this with prompt engineering or basic retrieval alone. This project takes a more structured approach: plan before answering, use tools when needed, verify claims explicitly, detect unsupported statements, and learn better tool-use policies over time through reinforcement learning.

The result is an agent that doesn't just generate answers — it measures and improves its own reliability.

How it works


Planner — breaks the user's query into sub-questions and decides whether a web search is needed.
Tool selection — chooses between answering directly or searching first, using either a rule-based policy or a Q-learning RL policy.
Answer generation — produces a grounded, context-aware response.
Claim extraction — pulls out individual factual claims from the generated answer.
Evidence retrieval and scoring — checks each claim against search results and scores it as supported, partially supported, or unsupported.
Reflection — if too many claims are unsupported, the agent revises its own answer to remove or correct them.
Confidence estimation — assigns a final confidence score based on the verification results.


Reinforcement learning component

The agent uses tabular Q-learning to decide when to answer directly versus when to search first, rather than relying purely on planner heuristics. The state representation includes query length, number of sub-questions, and the planner's search flag; the action space is a binary choice between answering directly or searching then answering. Rewards balance planner alignment, search cost, and response quality.

Evaluation

A benchmarking framework runs the agent across a set of test queries and computes the average hallucination rate, comparing the RL-based policy against the rule-based baseline. This gives a reproducible way to track whether changes to the agent actually improve factual reliability, rather than relying on guesswork.

Tech stack

Python, tabular Q-learning, DuckDuckGo search (via ddgs), and a local LLM for generation and reflection.

Project structure

agent/          → Planning, generation, reflection
verification/   → Claim extraction and scoring
tools/          → Web search integration
rl/             → Q-learning implementation
evaluation/     → Benchmarking framework
utils/          → LLM communication
main.py         → Interactive entry point

Future work

Planned extensions include embedding-based semantic verification, a PPO-based neural policy in place of tabular Q-learning, long-term memory across sessions, tool cost optimization, and a larger benchmark set beyond the current test queries.
