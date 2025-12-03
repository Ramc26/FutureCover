# **FutureCover 🛡️**

### **"How much Term Insurance do I actually need?"**

Most people pick a random number like **“1 Crore”** and hope it’s enough.
**FutureCover** helps you calculate the *scientifically accurate* financial safety net your family needs to maintain their lifestyle until your planned retirement age.

---

## 🤔 **The Logic: Capital Drawdown Method**

Unlike basic calculators that simply sum future expenses, FutureCover uses the **Capital Drawdown (Net Present Value)** approach — the same method used by professional financial planners.

It assumes two things happen simultaneously if you're not around:

1. **Inflation** increases your family’s monthly expenses each year.
2. **Investment Returns** grow the insurance claim amount (corpus) kept in the bank.

The tool computes the **exact corpus needed today** such that, when invested at a conservative rate (e.g., Fixed Deposits), it can fund your family's rising expenses for 30–40 years and hit **zero exactly when intended**.

![FutureCover Analysis Screenshot](./shots/Analysis.png)
---

## 🎛️ **Key Inputs**

### **1. Profile & Goal**

* **Current Age & Salary:** Benchmarks your financial stage.
* **Protection Goal (Target Age):** Insurance is needed only until:

  * Your dependents become financially independent, or
  * You reach your intended retirement age.

> **Example:**
> If you're 30 and plan to retire at 60, you need coverage for **30 years**.

---

### **2. Financials**

* **Monthly Expenses:** Categorized into:

  * **Needs:** Rent, Bills, Groceries
  * **Wants:** Dining Out, Shopping, Travel
* **Outstanding Loans:**

  * Added **on top** of the expense corpus.
  * Recurring expenses ≠ One-time liabilities
  * Loans must be settled *immediately*.

![Financial Inputs Overview](./shots/MoenyGo.png)
---

### **3. Market Assumptions**

* **Inflation (%):** Default 6%
* **Investment ROI (%):** Default 6–7% (safe Debt/FD instruments)

---

## 🧠 **The Math Behind It**

We use the **Present Value of a Growing Annuity** with the **Real Rate of Return**:

### **1. Real Rate of Return**

```
R_real = (1 + ROI) / (1 + Inflation) - 1
```

### **2. Corpus Required**

```
Corpus = AnnualExpense × [ (1 - (1 + R_real)^(-N)) / R_real ] × (1 + R_real)
```

> The final **(1 + R_real)** adjusts for expenses being required at the start of each cycle.

---

### **Why This Matters**

* If **ROI = Inflation**, they cancel out →
  **Corpus = Annual Expense × Years**

* If **ROI > Inflation**, money grows faster →
  **Lower cover needed**

* If **ROI < Inflation**, money loses buying power →
  **Higher cover needed**

---

## 📊 **Example Calculation**

### **Scenario**

* **Monthly Expenses:** ₹50,000 (₹6,00,000 annually)
* **Outstanding Loan:** ₹20 Lakhs
* **Tenure:** 30 Years
* **Inflation:** 6%
* **ROI (FD Rate):** 7%

---

### **Calculation**

* Since ROI (7%) grows faster than Inflation (6%),
  **Expense Corpus ≈ ₹1.68 Crores**

* Simple method gives:
  `₹50k × 12 × 30 = ₹1.8 Crores`
  → Investment returns **save you money**.

* Add Loan: **₹20 Lakhs**

### ✅ **Total Recommended Cover = ₹1.88 Crores**

---

## ✨ **Features**

### **📱 Mobile-First**

* Clean UI
* Collapsible sidebar
* Fully responsive layout

### **📉 Visual Analytics**

* Charts showing how coverage changes with age
* Inflation & ROI simulations

### **🥧 Spend Breakdown**

* Pie charts for Needs vs. Wants

### **📥 Download Report**

* Export a detailed analysis report as a text file

### **🇮🇳 Indian Context**

* Defaults designed for Indian financial conditions (Inflation, ROI, currency formatting)

---

## **Stay safe and insured! 🚀**

