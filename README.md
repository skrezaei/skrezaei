<img src="./assets/profile.svg" width="100%" alt="Saeed Rezaei — Python, Data Automation and Mathematical Modeling">

I turn spreadsheet workflows into repeatable Python scripts and build mathematical models to compare decisions under uncertainty.

### Selected work

**Excel to SQL Server** · Data automation

I use pandas to clean spreadsheet data and prepare it for loading into SQL Server.

**Hokm** · Simulation and decision-making

How do you choose a card when you can’t see the other hands? In this trick-taking game, the computer simulates several possible deals and compares candidate moves against the same hands. That keeps the comparison fair even when the sample is small.

### Modeling example · How much stock is enough?

Suppose demand ranges from 80 to 140 units. Each leftover unit costs one dollar, while each missed sale costs four. A short Python script checks every stock level against four illustrative demand scenarios.

| Units stocked | 80 | 100 | **120** | 140 |
| :--- | ---: | ---: | ---: | ---: |
| Expected cost | $108 | $43 | **$23** | $33 |

**120 units** minimizes expected cost. If a missed sale costs only $1, the best choice falls to **100 units**. The demand forecast stays the same.

[View the Python model ↗](https://github.com/skrezaei/skrezaei/blob/main/examples/inventory.py) &nbsp; · &nbsp; [Browse repositories ↗](https://github.com/skrezaei?tab=repositories)
