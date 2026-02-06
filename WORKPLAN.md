## **Use Case: Simple Allocation System**

### **The Problem:**
You run a warehouse that stores products in batches. When customers place orders, you need to allocate stock from available batches.

### **Business Rules:**
1. A **Batch** has a reference (like "batch-001"), a SKU (product code), a quantity, and an optional ETA (estimated time of arrival)
2. An **OrderLine** represents a customer order: order ID, SKU, and quantity needed
3. You can **allocate** an order line to a batch if:
   - The batch has the same SKU as the order
   - The batch has enough available quantity
4. **Preference rule**: Allocate from warehouse stock first (batches with no ETA), then from shipments (batches with ETA), earliest ETA first
5. You **cannot allocate** the same order line twice
6. You can **deallocate** to free up stock

### **Example Scenario:**
```
Batches:
- batch-001: 20 units of BLUE-VASE (in warehouse, no ETA)
- batch-002: 15 units of BLUE-VASE (arriving tomorrow)

Order comes in:
- Order ABC: 10 units of BLUE-VASE

Expected: Allocate to batch-001 (warehouse stock first)
Remaining: batch-001 has 10 units left
```

---

## **Why This Use Case is Perfect:**

✅ **Simple enough** to complete in a few hours
✅ **Rich enough** to demonstrate all 4 layers
✅ **Has real business logic** (allocation rules)
✅ **Clear entities** (Batch, OrderLine)
✅ **Needs transactions** (allocate multiple orders atomically)
✅ **Easy to test** at each layer
✅ **From the book** "Architecture Patterns with Python" - proven learning example

---

## **How to Solve It - Layer by Layer:**

### **Step 1: Domain Model (No DB)**
```
What you'll build:
- Batch class (reference, sku, qty, eta)
- OrderLine class (order_id, sku, qty)
- allocate() method on Batch
- deallocate() method on Batch
- available_quantity property

Tests you'll write:
- Can allocate if stock available
- Cannot allocate if insufficient stock
- Cannot allocate twice
- Deallocating frees up stock
- Prefers warehouse stock over shipments
```

### **Step 2: Service Layer**
```
What you'll build:
- allocate_order_line() service function
  - Takes order_line and list of batches
  - Finds best batch using domain rules
  - Returns the allocated batch reference

Tests you'll write:
- Service picks correct batch
- Service raises exception if cannot allocate
- Service respects allocation preferences
```

### **Step 3: Unit of Work + In-Memory Repo**
```
What you'll build:
- BatchRepository interface (add, get, list)
- InMemoryBatchRepository using a dict
- UnitOfWork to manage batches repo
- Update service to use UoW

Tests you'll write:
- Can retrieve batches from repo
- Service works with repo
- Can commit/rollback changes
```

### **Step 4: Real Database**
```
What you'll build:
- SQLAlchemy models
- SqlAlchemyBatchRepository
- Postgres connection
- Alembic migrations

Tests you'll write:
- Can save and retrieve from real DB
- End-to-end allocation test
- Transaction rollback works
```

---

## **Your Learning Path:**

1. **I'll show you Step 1** - The domain model with full code
2. **You try to implement it** - I'll guide you when stuck
3. **We review together** - I'll show you best practices
4. **Repeat for Steps 2, 3, 4**

Each step builds on the previous one, and you'll see **exactly why** each layer exists.

