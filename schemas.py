from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class BatchMachineAssignments(BaseModel):
    batch_id: int
    machine_id: int
    assigned_at_dt: Optional[Any]=None


class ReadBatchMachineAssignments(BaseModel):
    batch_id: int
    machine_id: int
    assigned_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Buyers(BaseModel):
    name: str
    gstin: Optional[str]=None
    contact: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    credit_limit: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadBuyers(BaseModel):
    name: str
    gstin: Optional[str]=None
    contact: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    credit_limit: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ByProductRevenues(BaseModel):
    batch_id: int
    by_product_type: str
    quantity_kg: float
    price_per_kg: float
    total_revenue: Optional[float]=None
    sale_date: str
    buyer_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadByProductRevenues(BaseModel):
    batch_id: int
    by_product_type: str
    quantity_kg: float
    price_per_kg: float
    total_revenue: Optional[float]=None
    sale_date: str
    buyer_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ComplianceDocuments(BaseModel):
    document_type: str
    lot_id: Optional[Union[int, float]]=None
    sales_order_id: Optional[Union[int, float]]=None
    file_url: str
    reference_number: Optional[str]=None
    issued_date: Optional[str]=None
    expiry_date: Optional[str]=None
    uploaded_by_id: int
    created_at_dt: Optional[Any]=None


class ReadComplianceDocuments(BaseModel):
    document_type: str
    lot_id: Optional[Union[int, float]]=None
    sales_order_id: Optional[Union[int, float]]=None
    file_url: str
    reference_number: Optional[str]=None
    issued_date: Optional[str]=None
    expiry_date: Optional[str]=None
    uploaded_by_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Godowns(BaseModel):
    name: str
    location: Optional[str]=None
    capacity_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadGodowns(BaseModel):
    name: str
    location: Optional[str]=None
    capacity_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class InventoryItems(BaseModel):
    item_type: str
    variety: Optional[str]=None
    grade: Optional[str]=None
    godown_id: int
    quantity_kg: float
    unit_cost: Optional[float]=None
    low_stock_threshold_kg: Optional[float]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadInventoryItems(BaseModel):
    item_type: str
    variety: Optional[str]=None
    grade: Optional[str]=None
    godown_id: int
    quantity_kg: float
    unit_cost: Optional[float]=None
    low_stock_threshold_kg: Optional[float]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class InventoryMovements(BaseModel):
    inventory_item_id: int
    movement_type: str
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    quantity_kg: float
    movement_dt: Optional[Any]=None
    notes: Optional[str]=None


class ReadInventoryMovements(BaseModel):
    inventory_item_id: int
    movement_type: str
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    quantity_kg: float
    movement_dt: Optional[Any]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class Machines(BaseModel):
    name: str
    machine_type: str
    status: str
    running_hours_total: Optional[float]=None
    last_service_date: Optional[str]=None
    next_service_due_hours: Optional[float]=None
    purchase_date: Optional[str]=None
    model_number: Optional[str]=None
    manufacturer: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMachines(BaseModel):
    name: str
    machine_type: str
    status: str
    running_hours_total: Optional[float]=None
    last_service_date: Optional[str]=None
    next_service_due_hours: Optional[float]=None
    purchase_date: Optional[str]=None
    model_number: Optional[str]=None
    manufacturer: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MaintenanceWorkOrders(BaseModel):
    machine_id: int
    raised_by_id: int
    closed_by_id: Optional[Union[int, float]]=None
    work_order_type: str
    description: Optional[str]=None
    status: str
    raised_at_dt: Optional[Any]=None
    closed_at_dt: Optional[Any]=None
    cost: Optional[float]=None
    notes: Optional[str]=None


class ReadMaintenanceWorkOrders(BaseModel):
    machine_id: int
    raised_by_id: int
    closed_by_id: Optional[Union[int, float]]=None
    work_order_type: str
    description: Optional[str]=None
    status: str
    raised_at_dt: Optional[Any]=None
    closed_at_dt: Optional[Any]=None
    cost: Optional[float]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class MillingBatches(BaseModel):
    lot_id: int
    operator_id: int
    shift: Optional[str]=None
    input_kg: float
    head_rice_kg: Optional[float]=None
    bran_kg: Optional[float]=None
    husk_kg: Optional[float]=None
    broken_kg: Optional[float]=None
    head_rice_recovery_pct: Optional[float]=None
    status: str
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadMillingBatches(BaseModel):
    lot_id: int
    operator_id: int
    shift: Optional[str]=None
    input_kg: float
    head_rice_kg: Optional[float]=None
    bran_kg: Optional[float]=None
    husk_kg: Optional[float]=None
    broken_kg: Optional[float]=None
    head_rice_recovery_pct: Optional[float]=None
    status: str
    start_time_dt: Optional[Any]=None
    end_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MillingCosts(BaseModel):
    batch_id: int
    cost_type: str
    amount: float
    cost_date: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMillingCosts(BaseModel):
    batch_id: int
    cost_type: str
    amount: float
    cost_date: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PaddyLots(BaseModel):
    supplier_id: int
    variety: str
    quantity_kg: float
    moisture_pct: Optional[float]=None
    quality_grade: Optional[str]=None
    purchase_price_per_kg: float
    intake_date: str
    mandi_receipt_url: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPaddyLots(BaseModel):
    supplier_id: int
    variety: str
    quantity_kg: float
    moisture_pct: Optional[float]=None
    quality_grade: Optional[str]=None
    purchase_price_per_kg: float
    intake_date: str
    mandi_receipt_url: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProcurementCosts(BaseModel):
    lot_id: int
    cost_type: str
    amount: float
    cost_date: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProcurementCosts(BaseModel):
    lot_id: int
    cost_type: str
    amount: float
    cost_date: str
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class QualityTests(BaseModel):
    lot_id: int
    batch_id: Optional[Union[int, float]]=None
    tested_by_id: int
    moisture_pct: Optional[float]=None
    broken_pct: Optional[float]=None
    chalky_pct: Optional[float]=None
    foreign_matter_pct: Optional[float]=None
    assigned_grade: Optional[str]=None
    is_compliant: int
    certificate_url: Optional[str]=None
    test_date_dt: Optional[Any]=None
    notes: Optional[str]=None


class ReadQualityTests(BaseModel):
    lot_id: int
    batch_id: Optional[Union[int, float]]=None
    tested_by_id: int
    moisture_pct: Optional[float]=None
    broken_pct: Optional[float]=None
    chalky_pct: Optional[float]=None
    foreign_matter_pct: Optional[float]=None
    assigned_grade: Optional[str]=None
    is_compliant: int
    certificate_url: Optional[str]=None
    test_date_dt: Optional[Any]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class QualityThresholds(BaseModel):
    grade_name: str
    max_moisture_pct: Optional[float]=None
    max_broken_pct: Optional[float]=None
    max_chalky_pct: Optional[float]=None
    max_foreign_matter_pct: Optional[float]=None
    updated_at_dt: Optional[Any]=None


class ReadQualityThresholds(BaseModel):
    grade_name: str
    max_moisture_pct: Optional[float]=None
    max_broken_pct: Optional[float]=None
    max_chalky_pct: Optional[float]=None
    max_foreign_matter_pct: Optional[float]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SalesOrderItems(BaseModel):
    sales_order_id: int
    inventory_item_id: int
    quantity_kg: float
    price_per_kg: float
    line_total: Optional[float]=None


class ReadSalesOrderItems(BaseModel):
    sales_order_id: int
    inventory_item_id: int
    quantity_kg: float
    price_per_kg: float
    line_total: Optional[float]=None
    class Config:
        from_attributes = True


class SalesOrders(BaseModel):
    buyer_id: int
    order_date: str
    total_value: Optional[float]=None
    gst_amount: Optional[float]=None
    dispatch_date: Optional[str]=None
    vehicle_number: Optional[str]=None
    invoice_url: Optional[str]=None
    eway_bill_ref: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSalesOrders(BaseModel):
    buyer_id: int
    order_date: str
    total_value: Optional[float]=None
    gst_amount: Optional[float]=None
    dispatch_date: Optional[str]=None
    vehicle_number: Optional[str]=None
    invoice_url: Optional[str]=None
    eway_bill_ref: Optional[str]=None
    status: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SpareParts(BaseModel):
    part_name: str
    part_number: Optional[str]=None
    compatible_machine_type: Optional[str]=None
    quantity_in_stock: int
    reorder_level: int
    unit_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSpareParts(BaseModel):
    part_name: str
    part_number: Optional[str]=None
    compatible_machine_type: Optional[str]=None
    quantity_in_stock: int
    reorder_level: int
    unit_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Suppliers(BaseModel):
    name: str
    contact: Optional[str]=None
    village: Optional[str]=None
    district: Optional[str]=None
    bank_account_number: Optional[str]=None
    bank_ifsc: Optional[str]=None
    bank_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSuppliers(BaseModel):
    name: str
    contact: Optional[str]=None
    village: Optional[str]=None
    district: Optional[str]=None
    bank_account_number: Optional[str]=None
    bank_ifsc: Optional[str]=None
    bank_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WorkOrderSpareParts(BaseModel):
    work_order_id: int
    spare_part_id: int
    quantity_used: int


class ReadWorkOrderSpareParts(BaseModel):
    work_order_id: int
    spare_part_id: int
    quantity_used: int
    class Config:
        from_attributes = True




class PostSpareParts(BaseModel):
    part_name: str = Field(..., max_length=150)
    part_number: Optional[str]=None
    compatible_machine_type: Optional[str]=None
    quantity_in_stock: Union[int, float] = Field(...)
    reorder_level: Union[int, float] = Field(...)
    unit_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSparePartsId(BaseModel):
    id: str = Field(..., max_length=100)
    part_name: str = Field(..., max_length=150)
    part_number: Optional[str]=None
    compatible_machine_type: Optional[str]=None
    quantity_in_stock: Union[int, float] = Field(...)
    reorder_level: Union[int, float] = Field(...)
    unit_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPaddyLots(BaseModel):
    supplier_id: Union[int, float] = Field(...)
    variety: str = Field(..., max_length=100)
    quantity_kg: Any = Field(...)
    moisture_pct: Optional[Any]=None
    quality_grade: Optional[str]=None
    purchase_price_per_kg: Any = Field(...)
    intake_date: str = Field(..., max_length=100)
    mandi_receipt_url: Optional[str]=None
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaddyLotsId(BaseModel):
    id: str = Field(..., max_length=100)
    supplier_id: Union[int, float] = Field(...)
    variety: str = Field(..., max_length=100)
    quantity_kg: Any = Field(...)
    moisture_pct: Optional[Any]=None
    quality_grade: Optional[str]=None
    purchase_price_per_kg: Any = Field(...)
    intake_date: str = Field(..., max_length=100)
    mandi_receipt_url: Optional[str]=None
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSalesOrders(BaseModel):
    buyer_id: Union[int, float] = Field(...)
    order_date: str = Field(..., max_length=100)
    total_value: Optional[Any]=None
    gst_amount: Optional[Any]=None
    dispatch_date: Optional[str]=None
    vehicle_number: Optional[str]=None
    invoice_url: Optional[str]=None
    eway_bill_ref: Optional[str]=None
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSalesOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    buyer_id: Union[int, float] = Field(...)
    order_date: str = Field(..., max_length=100)
    total_value: Optional[Any]=None
    gst_amount: Optional[Any]=None
    dispatch_date: Optional[str]=None
    vehicle_number: Optional[str]=None
    invoice_url: Optional[str]=None
    eway_bill_ref: Optional[str]=None
    status: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMillingBatches(BaseModel):
    lot_id: Union[int, float] = Field(...)
    operator_id: Union[int, float] = Field(...)
    shift: Optional[str]=None
    input_kg: Any = Field(...)
    head_rice_kg: Optional[Any]=None
    bran_kg: Optional[Any]=None
    husk_kg: Optional[Any]=None
    broken_kg: Optional[Any]=None
    head_rice_recovery_pct: Optional[Any]=None
    status: str = Field(..., max_length=50)
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMillingBatchesId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    operator_id: Union[int, float] = Field(...)
    shift: Optional[str]=None
    input_kg: Any = Field(...)
    head_rice_kg: Optional[Any]=None
    bran_kg: Optional[Any]=None
    husk_kg: Optional[Any]=None
    broken_kg: Optional[Any]=None
    head_rice_recovery_pct: Optional[Any]=None
    status: str = Field(..., max_length=50)
    start_time_dt: Optional[str]=None
    end_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventoryMovements(BaseModel):
    inventory_item_id: Union[int, float] = Field(...)
    movement_type: str = Field(..., max_length=30)
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    quantity_kg: Any = Field(...)
    movement_dt: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryMovementsId(BaseModel):
    id: str = Field(..., max_length=100)
    inventory_item_id: Union[int, float] = Field(...)
    movement_type: str = Field(..., max_length=30)
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    quantity_kg: Any = Field(...)
    movement_dt: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaintenanceWorkOrders(BaseModel):
    machine_id: Union[int, float] = Field(...)
    raised_by_id: Union[int, float] = Field(...)
    closed_by_id: Optional[Union[int, float]]=None
    work_order_type: str = Field(..., max_length=30)
    description: Optional[str]=None
    status: str = Field(..., max_length=30)
    raised_at_dt: Optional[str]=None
    closed_at_dt: Optional[str]=None
    cost: Optional[Any]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaintenanceWorkOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    machine_id: Union[int, float] = Field(...)
    raised_by_id: Union[int, float] = Field(...)
    closed_by_id: Optional[Union[int, float]]=None
    work_order_type: str = Field(..., max_length=30)
    description: Optional[str]=None
    status: str = Field(..., max_length=30)
    raised_at_dt: Optional[str]=None
    closed_at_dt: Optional[str]=None
    cost: Optional[Any]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventoryItems(BaseModel):
    item_type: str = Field(..., max_length=50)
    variety: Optional[str]=None
    grade: Optional[str]=None
    godown_id: Union[int, float] = Field(...)
    quantity_kg: Any = Field(...)
    unit_cost: Optional[Any]=None
    low_stock_threshold_kg: Optional[Any]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    item_type: str = Field(..., max_length=50)
    variety: Optional[str]=None
    grade: Optional[str]=None
    godown_id: Union[int, float] = Field(...)
    quantity_kg: Any = Field(...)
    unit_cost: Optional[Any]=None
    low_stock_threshold_kg: Optional[Any]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostByProductRevenues(BaseModel):
    batch_id: Union[int, float] = Field(...)
    by_product_type: str = Field(..., max_length=50)
    quantity_kg: Any = Field(...)
    price_per_kg: Any = Field(...)
    total_revenue: Optional[Any]=None
    sale_date: str = Field(..., max_length=100)
    buyer_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutByProductRevenuesId(BaseModel):
    id: str = Field(..., max_length=100)
    batch_id: Union[int, float] = Field(...)
    by_product_type: str = Field(..., max_length=50)
    quantity_kg: Any = Field(...)
    price_per_kg: Any = Field(...)
    total_revenue: Optional[Any]=None
    sale_date: str = Field(..., max_length=100)
    buyer_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGodowns(BaseModel):
    name: str = Field(..., max_length=150)
    location: Optional[str]=None
    capacity_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGodownsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    location: Optional[str]=None
    capacity_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComplianceDocuments(BaseModel):
    document_type: str = Field(..., max_length=100)
    lot_id: Optional[Union[int, float]]=None
    sales_order_id: Optional[Union[int, float]]=None
    file_url: str = Field(..., max_length=100)
    reference_number: Optional[str]=None
    issued_date: Optional[str]=None
    expiry_date: Optional[str]=None
    uploaded_by_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutComplianceDocumentsId(BaseModel):
    id: str = Field(..., max_length=100)
    document_type: str = Field(..., max_length=100)
    lot_id: Optional[Union[int, float]]=None
    sales_order_id: Optional[Union[int, float]]=None
    file_url: str = Field(..., max_length=100)
    reference_number: Optional[str]=None
    issued_date: Optional[str]=None
    expiry_date: Optional[str]=None
    uploaded_by_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBuyers(BaseModel):
    name: str = Field(..., max_length=150)
    gstin: Optional[str]=None
    contact: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    credit_limit: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBuyersId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    gstin: Optional[str]=None
    contact: Optional[str]=None
    email: Optional[str]=None
    address: Optional[str]=None
    credit_limit: Optional[Any]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBatchMachineAssignments(BaseModel):
    batch_id: Union[int, float] = Field(...)
    machine_id: Union[int, float] = Field(...)
    assigned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBatchMachineAssignmentsId(BaseModel):
    id: str = Field(..., max_length=100)
    batch_id: Union[int, float] = Field(...)
    machine_id: Union[int, float] = Field(...)
    assigned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQualityTests(BaseModel):
    lot_id: Union[int, float] = Field(...)
    batch_id: Optional[Union[int, float]]=None
    tested_by_id: Union[int, float] = Field(...)
    moisture_pct: Optional[Any]=None
    broken_pct: Optional[Any]=None
    chalky_pct: Optional[Any]=None
    foreign_matter_pct: Optional[Any]=None
    assigned_grade: Optional[str]=None
    is_compliant: Union[int, float] = Field(...)
    certificate_url: Optional[str]=None
    test_date_dt: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutQualityTestsId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    batch_id: Optional[Union[int, float]]=None
    tested_by_id: Union[int, float] = Field(...)
    moisture_pct: Optional[Any]=None
    broken_pct: Optional[Any]=None
    chalky_pct: Optional[Any]=None
    foreign_matter_pct: Optional[Any]=None
    assigned_grade: Optional[str]=None
    is_compliant: Union[int, float] = Field(...)
    certificate_url: Optional[str]=None
    test_date_dt: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PostMachines(BaseModel):
    name: str = Field(..., max_length=150)
    machine_type: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    running_hours_total: Optional[Any]=None
    last_service_date: Optional[str]=None
    next_service_due_hours: Optional[Any]=None
    purchase_date: Optional[str]=None
    model_number: Optional[str]=None
    manufacturer: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMachinesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    machine_type: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    running_hours_total: Optional[Any]=None
    last_service_date: Optional[str]=None
    next_service_due_hours: Optional[Any]=None
    purchase_date: Optional[str]=None
    model_number: Optional[str]=None
    manufacturer: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSuppliers(BaseModel):
    name: str = Field(..., max_length=150)
    contact: Optional[str]=None
    village: Optional[str]=None
    district: Optional[str]=None
    bank_account_number: Optional[str]=None
    bank_ifsc: Optional[str]=None
    bank_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSuppliersId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    contact: Optional[str]=None
    village: Optional[str]=None
    district: Optional[str]=None
    bank_account_number: Optional[str]=None
    bank_ifsc: Optional[str]=None
    bank_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSalesOrderItems(BaseModel):
    sales_order_id: Union[int, float] = Field(...)
    inventory_item_id: Union[int, float] = Field(...)
    quantity_kg: Any = Field(...)
    price_per_kg: Any = Field(...)
    line_total: Optional[Any]=None

    class Config:
        from_attributes = True



class PutSalesOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    sales_order_id: Union[int, float] = Field(...)
    inventory_item_id: Union[int, float] = Field(...)
    quantity_kg: Any = Field(...)
    price_per_kg: Any = Field(...)
    line_total: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMillingCosts(BaseModel):
    batch_id: Union[int, float] = Field(...)
    cost_type: str = Field(..., max_length=100)
    amount: Any = Field(...)
    cost_date: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMillingCostsId(BaseModel):
    id: str = Field(..., max_length=100)
    batch_id: Union[int, float] = Field(...)
    cost_type: str = Field(..., max_length=100)
    amount: Any = Field(...)
    cost_date: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProcurementCosts(BaseModel):
    lot_id: Union[int, float] = Field(...)
    cost_type: str = Field(..., max_length=100)
    amount: Any = Field(...)
    cost_date: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProcurementCostsId(BaseModel):
    id: str = Field(..., max_length=100)
    lot_id: Union[int, float] = Field(...)
    cost_type: str = Field(..., max_length=100)
    amount: Any = Field(...)
    cost_date: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQualityThresholds(BaseModel):
    grade_name: str = Field(..., max_length=20)
    max_moisture_pct: Optional[Any]=None
    max_broken_pct: Optional[Any]=None
    max_chalky_pct: Optional[Any]=None
    max_foreign_matter_pct: Optional[Any]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutQualityThresholdsId(BaseModel):
    id: str = Field(..., max_length=100)
    grade_name: str = Field(..., max_length=20)
    max_moisture_pct: Optional[Any]=None
    max_broken_pct: Optional[Any]=None
    max_chalky_pct: Optional[Any]=None
    max_foreign_matter_pct: Optional[Any]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkOrderSpareParts(BaseModel):
    work_order_id: Union[int, float] = Field(...)
    spare_part_id: Union[int, float] = Field(...)
    quantity_used: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutWorkOrderSparePartsId(BaseModel):
    id: str = Field(..., max_length=100)
    work_order_id: Union[int, float] = Field(...)
    spare_part_id: Union[int, float] = Field(...)
    quantity_used: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSparePartsIdQueryParams(BaseModel):
    """Query parameter validation for get_spare_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSparePartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_spare_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaddyLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_paddy_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaddyLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_paddy_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSalesOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_sales_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalesOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_sales_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMillingBatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_milling_batches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMillingBatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_milling_batches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryMovementsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_movements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryMovementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_movements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaintenanceWorkOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_maintenance_work_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaintenanceWorkOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_maintenance_work_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetByProductRevenuesIdQueryParams(BaseModel):
    """Query parameter validation for get_by_product_revenues_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteByProductRevenuesIdQueryParams(BaseModel):
    """Query parameter validation for delete_by_product_revenues_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGodownsIdQueryParams(BaseModel):
    """Query parameter validation for get_godowns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGodownsIdQueryParams(BaseModel):
    """Query parameter validation for delete_godowns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetComplianceDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_compliance_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteComplianceDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_compliance_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBuyersIdQueryParams(BaseModel):
    """Query parameter validation for get_buyers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBuyersIdQueryParams(BaseModel):
    """Query parameter validation for delete_buyers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBatchMachineAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_batch_machine_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBatchMachineAssignmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_batch_machine_assignments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQualityTestsIdQueryParams(BaseModel):
    """Query parameter validation for get_quality_tests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQualityTestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_quality_tests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMachinesIdQueryParams(BaseModel):
    """Query parameter validation for get_machines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMachinesIdQueryParams(BaseModel):
    """Query parameter validation for delete_machines_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for get_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSuppliersIdQueryParams(BaseModel):
    """Query parameter validation for delete_suppliers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSalesOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_sales_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalesOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sales_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMillingCostsIdQueryParams(BaseModel):
    """Query parameter validation for get_milling_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMillingCostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_milling_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProcurementCostsIdQueryParams(BaseModel):
    """Query parameter validation for get_procurement_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProcurementCostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_procurement_costs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQualityThresholdsIdQueryParams(BaseModel):
    """Query parameter validation for get_quality_thresholds_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQualityThresholdsIdQueryParams(BaseModel):
    """Query parameter validation for delete_quality_thresholds_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWorkOrderSparePartsIdQueryParams(BaseModel):
    """Query parameter validation for get_work_order_spare_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWorkOrderSparePartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_work_order_spare_parts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
