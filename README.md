# Product Recommendation Agent System (A2A)

A sophisticated Agent-to-Agent (A2A) system for intelligent product recommendations and query handling. This system uses multiple specialized agents that work together to provide accurate, context-aware product recommendations and answers to user queries.

## 🏗️ System Architecture

The system consists of 5 main agents, each with specific responsibilities:

### 1. **Orchestration Agent** (`orchestration_agent.py`)

- **Role**: Main coordinator and entry point for all user queries
- **Responsibilities**:
  - Query classification and routing
  - Category matching and validation
  - Flow control and agent handoffs
  - Initial query analysis

### 2. **Follow-up Agent** (`follow_up_agent.py`)

- **Role**: Context gathering and detail collection
- **Responsibilities**:
  - Ask follow-up questions when queries lack sufficient detail
  - Fetch category-specific quiz questions from database
  - Ensure queries have enough context for accurate recommendations

### 3. **Product Recommendation from Database Agent** (`product_recommendation_from_database_agent.py`)

- **Role**: Database-driven product recommendations
- **Responsibilities**:
  - Fetch products by category, price range, and keywords
  - Provide specific product recommendations from database
  - Handle structured product queries

### 4. **Global Product Recommendation Agent** (`global_product_recommendation_agent.py`)

- **Role**: General product recommendations when category is not found
- **Responsibilities**:
  - Provide broad product recommendations
  - Handle queries without specific category matches
  - Fallback for general product-related queries

### 5. **Product Queries Agent** (`product_queries_agent.py`)

- **Role**: Handle product-related questions and guidance
- **Responsibilities**:
  - Product comparison guidance
  - Research tips and best practices
  - Troubleshooting guidance
  - Feature explanations


## 🛠️ Tools and Functions

### Orchestration Agent Tools

- `fetch_categories()`: Retrieves all available product categories from database
- `fetch_quiz_questions_by_category()`: Gets category-specific quiz questions
- `follow_up_agent`: Tool for collecting missing details

### Follow-up Agent Tools

- `fetch_quiz_questions_by_category(category_id)`: Fetches specific questions for a category

### Product Recommendation from DB Agent Tools

- `fetch_products_by_category(category_id, price_range, keywords)`: Retrieves products with filters

### Product Queries Agent Tools

- `get_comparison_guidance(product_type)`: Provides comparison guidance
- `get_research_tips()`: Offers research best practices
- `get_troubleshooting_guidance(product_type, issue_description)`: Troubleshooting help

## 🔄 Detailed Flow Process

### 1. **Initial Query Processing**

```
User submits query → Orchestration Agent receives query
```

### 2. **Query Classification**

- Orchestration Agent analyzes if query is product-related
- If NOT product-related: Process stops immediately
- If product-related: Continue to next step

### 3. **Category Matching**

- System fetches available categories from database
- Attempts to match query with specific product categories
- Two possible outcomes:
  - **Category Found**: Proceed to follow-up questions
  - **Category Not Found**: Route to Global Product Recommendation Agent

### 4. **Follow-up Questions**

When category is found, the system determines question type:

- **If Category ID exists**: Ask category-specific questions from database
- **If Category ID is null**: Ask general questions from database

### 5. **Product Recommendation Process**

After gathering sufficient details:

- **Category + Price Range + Keywords**: Use Product Recommendation from Database Agent
- **General product queries**: Use Product Queries Agent for guidance, comparison, troubleshooting

### 6. **Fallback Scenarios**

- **No category match but still product-related**: Global Product Recommendation Agent
- **Product queries (comparison, features, issues)**: Product Queries Agent

## 📊 Agent Communication Flow

```
Orchestration Agent
    ├── Follow-up Agent (as tool)
    ├── Product Recommendation from DB Agent
    ├── Global Product Recommendation Agent
    └── Product Queries Agent

Follow-up Agent
    ├── Product Recommendation from DB Agent
    ├── Global Product Recommendation Agent
    └── Product Queries Agent

Product Recommendation from DB Agent
    └── Global Product Recommendation Agent
```

## 🎯 Use Cases

### 1. **Specific Product Recommendation**

```
User: "I need a laptop under $1000 for gaming"
Flow: Orchestration → Category Match → Follow-up → Product Recommendation from DB
```

### 2. **General Product Guidance**

```
User: "How do I choose a good smartphone?"
Flow: Orchestration → Category Match → Follow-up → Product Queries Agent
```

### 3. **No Category Match**

```
User: "Recommend me some tech gadgets"
Flow: Orchestration → No Category → Global Product Recommendation Agent
```

### 4. **Product Comparison**

```
User: "Which is better: iPhone vs Samsung?"
Flow: Orchestration → Product Queries Agent
```
