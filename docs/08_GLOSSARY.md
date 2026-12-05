# 8. Glossary

## Business entities

- **Distributor:** the company selling and supplying products to business customers. In the initial Order Desk model, the distributor is the organisation using the application.
- **Customer:** a business account that places an order with the distributor. A customer is not the same as a delivery address or an individual contact.
- **ShipTo:** the delivery destination associated with a customer. A customer may have one or multiple ShipTo addresses. The ShipTo address must not be inferred when it is missing or ambiguous.
- **Product:** a product offered by the distributor and represented in the distributor's product catalogue. A product has an internal identifier or SKU.
- **Catalogue:** the distributor-maintained product master data used to identify and validate products in incoming orders. It is not the customer's own product master.
- **Customer SKU:** a product identifier used by a specific customer. It may differ from the distributor's internal SKU and may require an explicit mapping.
- **Product matching:** the process of identifying which catalogue product corresponds to an incoming order line. A match may be exact, suggested, ambiguous, or unresolved.

## Order and document processing

- **Order intake:** receiving an incoming customer purchase order and turning its information into a structured order draft.
- **Order:** the structured business record representing a customer's purchase request. Its `order_number` is assigned by Order Desk. The customer's own reference is `customer_reference`.
- **Order header:** order-level information such as customer, customer order number, order date, and ShipTo destination.
- **Line item:** an individual product row in an order, containing information such as product identifier, description, quantity, unit, and possibly price.
- **Document:** an uploaded source file associated with an order, such as a PDF or XLSX purchase order.
- **Processing attempt:** one execution of document extraction and related processing. A document may have multiple attempts; each attempt must remain distinguishable in the processing history.
- **Extraction:** obtaining structured values from an uploaded document.
- **Validation:** checking whether extracted or entered values meet defined business and data requirements.
- **Human review:** an employee checks extracted values, resolves issues, and corrects information before approval.
- **Human approval:** an explicit employee action authorising an order to proceed to export. Review and approval are separate steps.

## Data quality and provenance

- **Extracted value:** a value obtained directly from the source document by a processing component.
- **Suggested value:** a proposed value, such as a catalogue match, that has not yet been confirmed by a human.
- **Human-confirmed value:** a value explicitly entered, selected, or corrected by an employee. An exact system match is `suggested` until that happens. Reprocessing must not overwrite a human-confirmed value.
- **Ground truth:** manually verified correct data used as a reference when evaluating extraction and matching accuracy.
- **Unresolved value:** a missing, ambiguous, or invalid value that requires human attention. The system must not silently guess or fabricate it.

## Technical and commercial terms

- **CSV export:** a structured CSV file generated from an eligible, approved order. The initial prototype uses a documented demonstration format; a customer-specific ERP import format requires separate validation and agreement.
- **ERP:** enterprise resource planning system used by a business to manage operations, including orders and inventory.
- **Human-in-the-loop:** an approach in which a person reviews and controls the use of automated processing results.
- **ICP:** ideal customer profile — the type of organisation most likely to experience the target problem and potentially purchase the solution.
- **Paid pilot:** a limited, time-boxed engagement with a customer to validate the solution in an agreed real-world workflow.

## Terminology rules

- Use **Distributor** for the organisation operating Order Desk, and **Customer** for the business placing an order.
- Use **Catalogue** for the distributor's product master data.
- Use **Customer SKU** only for an identifier originating from the customer's ordering context.
- Use **ShipTo** for the delivery destination, not as a synonym for Customer.
- Use **Document** for the uploaded source file and **Order** for the structured business record.
- Keep extracted, suggested, and human-confirmed values distinguishable throughout processing.
- Do not treat human review as equivalent to explicit approval.
- Do not describe the demonstration CSV as a validated customer-specific ERP integration.
- Do not describe customer discovery tasks as application coding tasks.
- The local prototype does not create customers from the review screen. Unknown customers stay unresolved.
