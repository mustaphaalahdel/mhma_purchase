[العربية](README.ar.md)

# MHMA Purchase (`mhma_purchase`)

Custom Odoo module (Odoo 17) that extends the **Purchase** workflow with better product coding/display, quotation governance, vendor bill controls, and integrations with request/specification flows.

> Note: This is a custom module (not an official OCA module). The documentation structure follows an OCA-like style.

## Table of contents
- [Overview](#overview)
- [Key features](#key-features)
  - [Product & category enhancements](#product--category-enhancements)
  - [Purchase order & quotation workflow](#purchase-order--quotation-workflow)
  - [Receiving & vendor handling](#receiving--vendor-handling)
  - [Purchasing catalog](#purchasing-catalog)
  - [PDF reports](#pdf-reports)
  - [Security & governance](#security--governance)
  - [Localization](#localization)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Known issues / Limitations](#known-issues--limitations)
- [Roadmap](#roadmap)
- [Bug Tracker](#bug-tracker)
- [Credits](#credits)
- [Maintainers](#maintainers)
- [License](#license)

## Overview
`mhma_purchase` adds practical enhancements to purchase operations, focusing on:
- **Better item identification** (coding, sequences, detailed display name).
- **Controlled quotation process** (conditions/specs, confirmation lock).
- **Financial governance** (require supplier invoice attachment before vendor bill creation).
- **Traceability** (linking purchase orders to requests, guidance, and specification approvals where applicable).
- **Bilingual support** (AR/EN UI labels and improved terminology).

## Key features

### Product & category enhancements
- **Composite products (fixed asset as one unit)**
  - Supports products composed of multiple components but treated as **one fixed asset** with **one cost** and depreciation (monthly or yearly).

- **Product properties sequencing**
  - Adds a sequence field for product-related properties/records to ensure consistent ordering.

- **Product category coding**
  - Automatically generates a coding sequence for products based on their categories.

- **Detailed product display name**
  - Displays a richer product name including:
    - Internal reference
    - Name
    - Unit of measure
    - Country of manufacture

- **Hierarchical serial coding for internal reference**
  - Internal reference format based on parent categories, for example:
    - Main category code → sub-category code → … → product variant sequence number

- **Stock Unit naming**
  - Clarifies/extends the concept of the product variant unit used in stock operations (custom naming such as “pen”, “device”, “box”, etc. while still relying on Odoo UoM).

- **Advanced product search (in Purchase Orders)**
  - Search by a single value across:
    - Internal reference
    - Name
    - Display name
    - Barcode
    - Product template tags
    - Additional product tags

### Purchase order & quotation workflow
- **Automatic LOT/Serial name generation after PO confirmation**
  - If lot name is not provided (or not important), generate it automatically from the **expiration date** (day/month/year) after confirming the Purchase Order.

- **Link Purchase Orders with item specification approvals**
  - Connects Purchase Orders with approved specifications defined by a specifications committee (when used in your process).

- **Link Purchase Orders with purchase requests / purchase guidance**
  - When items are requested and not available (or insufficient in stock), the process can produce a purchase request or guidance; once approved, it is linked to the Purchase Order for traceability.

- **Supplier invoice attachment required**
  - Prevents creating a vendor bill for the PO unless the **supplier invoice document** is attached.

- **Payable recipient (Payable To)**
  - The payable recipient can be:
    - A vendor, or
    - An employee who purchased via cash/advance (custody)

- **Quotation request from requested items**
  - Select requested items (with specifications/conditions) to send to suppliers as a quotation request.

- **Quotation confirmation lock**
  - After confirming the quotation, purchase officers cannot modify requested items and conditions.

- **Purchase Order line details**
  - Enhances line-level visibility including:
    - Purchase request reference
    - Product
    - Description
    - UoM
    - Quantity
    - Unit price
    - Subtotal (excl. tax)
    - Total (incl. tax)
    - Taxes

### Receiving & vendor handling
- **Set vendor from contact during receipt**
  - When receiving products (stock receipt), the vendor can be assigned based on the selected contact workflow.

### Purchasing catalog
- **Vendor price catalog**
  - Maintains a vendor price list per product variant, including the **last purchase price** from that vendor.

### PDF reports
- **Quotation PDF**
  - Prints requested items and conditions/specifications to send to suppliers for pricing.

### Security & governance
- **Auditor / reviewer read-only access**
  - Adds a full read-only access role for purchase models for reviewers/auditors.

### Localization
- **Arabic & English support (AR/EN)**
  - Includes UI translations and terminology improvements.
  - Example: adjusts the Purchase Order partner label from “Vendor” to “Payable To” where applicable.

## Installation
1. Add `mhma_purchase` to your Odoo addons path.
2. Restart the Odoo server.
3. Enable **Developer Mode**.
4. Go to **Apps** → **Update Apps List**.
5. Search for `mhma_purchase` and click **Install**.

## Configuration
- Configure user roles:
  - Purchase users / purchase officers
  - Purchase accountant / finance users (for billing controls)
  - Auditor/reviewer (read-only)
- Configure product categories coding rules and sequences (if exposed via settings in your implementation).
- Configure the quotation request process (conditions/specs) based on your organization procedures.

## Usage
- Create or select requested items (with specifications/conditions) and send as a quotation request.
- Confirm the quotation to lock items and conditions.
- Create/confirm the Purchase Order linked to request/guidance/specification flow (if used).
- Attach supplier invoice document before creating the vendor bill.
- Use the “Payable To” field to set vendor or employee (custody purchase).
- Use the purchase catalog to review vendor last prices per product variant.
- Print quotation PDF with items and conditions.

## Known issues / Limitations
- None documented yet. Please report issues via GitHub.

## Roadmap
- Improve validation messages and edge-case handling for attachments and locking rules.
- Extend catalog analytics (trend / historical comparisons).

## Bug Tracker
Bugs and feature requests can be reported in GitHub Issues of this repository.

## Credits

### Authors
- Mustapha Alahdel

### Contributors
- Community contributions are welcome (PRs).

## Maintainers
This module is maintained by **Mustapha Alahdel**.

## License
This module is released under the license specified in `__manifest__.py`.
