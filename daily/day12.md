# Day 12 – Introduction to n8n

## Objective
Build my first visual AI automation workflow using n8n and Groq.

## Workflow
Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

## What I Learned

### 1. Triggers
Triggers start an automation workflow. I used Manual Trigger to start my workflow.

### 2. Nodes
Nodes are individual steps that perform different tasks in an automation workflow.

### 3. JSON Items
JSON items store and transfer structured information between workflow nodes.

### 4. Expressions
Expressions help access and process data dynamically.

Examples:
- `{{ $json.title }}`
- `{{ $json.extract.slice(0, 800) }}`

### 5. LLM Integration
I connected the Groq Chat Model to the Basic LLM Chain to generate simple revision notes.

## Result
Successfully created and executed my first n8n workflow. All four nodes executed successfully and generated exactly three revision bullet points.

## Tools Used
- n8n
- Groq
- Wikipedia REST API
- JSON