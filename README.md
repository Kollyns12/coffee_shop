# Coffee Shop Domain Modeling

## Overview
This project models a Coffee Shop domain using Python and object-oriented programming. It demonstrates class design, object relationships, data validation, and aggregate methods.

### Entities
- **Customer** — represents a coffee shop customer.  
- **Coffee** — represents a type of coffee sold.  
- **Order** — represents a purchase of a coffee by a customer.  

### Relationships
- A `Customer` can place many `Orders`.  
- A `Coffee` can appear in many `Orders`.  
- An `Order` belongs to one `Customer` and one `Coffee`.  

---

## Features
- Create `Customer` and `Coffee` objects with input validation.  
- Place orders using `Customer.create_order(coffee, price)`.  
- Retrieve all orders for a customer or a coffee.  
- Retrieve all unique coffees a customer has ordered.  
- Retrieve all unique customers who have ordered a coffee.  
- Compute total number of orders and average price per coffee.  
- Determine the “most aficionado” customer for a given coffee.  

---

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd coffee_shop
