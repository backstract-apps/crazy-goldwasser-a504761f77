from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class BatchMachineAssignments(Base):
    __tablename__ = "batch_machine_assignments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(Integer)
    machine_id = Column(Integer)
    assigned_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Buyers(Base):
    __tablename__ = "buyers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    gstin = Column(String, nullable=True)
    contact = Column(String, nullable=True)
    email = Column(String, nullable=True)
    address = Column(String, nullable=True)
    credit_limit = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ByProductRevenues(Base):
    __tablename__ = "by_product_revenues"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(Integer)
    by_product_type = Column(String)
    quantity_kg = Column(Float)
    price_per_kg = Column(Float)
    total_revenue = Column(Float, nullable=True)
    sale_date = Column(String)
    buyer_name = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ComplianceDocuments(Base):
    __tablename__ = "compliance_documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    document_type = Column(String)
    lot_id = Column(Integer, nullable=True)
    sales_order_id = Column(Integer, nullable=True)
    file_url = Column(String)
    reference_number = Column(String, nullable=True)
    issued_date = Column(String, nullable=True)
    expiry_date = Column(String, nullable=True)
    uploaded_by_id = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Godowns(Base):
    __tablename__ = "godowns"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    location = Column(String, nullable=True)
    capacity_kg = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class InventoryItems(Base):
    __tablename__ = "inventory_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    item_type = Column(String)
    variety = Column(String, nullable=True)
    grade = Column(String, nullable=True)
    godown_id = Column(Integer)
    quantity_kg = Column(Float)
    unit_cost = Column(Float, nullable=True)
    low_stock_threshold_kg = Column(Float, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class InventoryMovements(Base):
    __tablename__ = "inventory_movements"

    id = Column(Integer, primary_key=True, autoincrement=True)
    inventory_item_id = Column(Integer)
    movement_type = Column(String)
    reference_type = Column(String, nullable=True)
    reference_id = Column(Integer, nullable=True)
    quantity_kg = Column(Float)
    movement_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    notes = Column(String, nullable=True)


class Machines(Base):
    __tablename__ = "machines"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    machine_type = Column(String)
    status = Column(String)
    running_hours_total = Column(Float, nullable=True)
    last_service_date = Column(String, nullable=True)
    next_service_due_hours = Column(Float, nullable=True)
    purchase_date = Column(String, nullable=True)
    model_number = Column(String, nullable=True)
    manufacturer = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MaintenanceWorkOrders(Base):
    __tablename__ = "maintenance_work_orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    machine_id = Column(Integer)
    raised_by_id = Column(Integer)
    closed_by_id = Column(Integer, nullable=True)
    work_order_type = Column(String)
    description = Column(String, nullable=True)
    status = Column(String)
    raised_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    closed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    cost = Column(Float, nullable=True)
    notes = Column(String, nullable=True)


class MillingBatches(Base):
    __tablename__ = "milling_batches"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_id = Column(Integer)
    operator_id = Column(Integer)
    shift = Column(String, nullable=True)
    input_kg = Column(Float)
    head_rice_kg = Column(Float, nullable=True)
    bran_kg = Column(Float, nullable=True)
    husk_kg = Column(Float, nullable=True)
    broken_kg = Column(Float, nullable=True)
    head_rice_recovery_pct = Column(Float, nullable=True)
    status = Column(String)
    start_time_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    end_time_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MillingCosts(Base):
    __tablename__ = "milling_costs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    batch_id = Column(Integer)
    cost_type = Column(String)
    amount = Column(Float)
    cost_date = Column(String)
    notes = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PaddyLots(Base):
    __tablename__ = "paddy_lots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_id = Column(Integer)
    variety = Column(String)
    quantity_kg = Column(Float)
    moisture_pct = Column(Float, nullable=True)
    quality_grade = Column(String, nullable=True)
    purchase_price_per_kg = Column(Float)
    intake_date = Column(String)
    mandi_receipt_url = Column(String, nullable=True)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProcurementCosts(Base):
    __tablename__ = "procurement_costs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_id = Column(Integer)
    cost_type = Column(String)
    amount = Column(Float)
    cost_date = Column(String)
    notes = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class QualityTests(Base):
    __tablename__ = "quality_tests"

    id = Column(Integer, primary_key=True, autoincrement=True)
    lot_id = Column(Integer)
    batch_id = Column(Integer, nullable=True)
    tested_by_id = Column(Integer)
    moisture_pct = Column(Float, nullable=True)
    broken_pct = Column(Float, nullable=True)
    chalky_pct = Column(Float, nullable=True)
    foreign_matter_pct = Column(Float, nullable=True)
    assigned_grade = Column(String, nullable=True)
    is_compliant = Column(Integer)
    certificate_url = Column(String, nullable=True)
    test_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    notes = Column(String, nullable=True)


class QualityThresholds(Base):
    __tablename__ = "quality_thresholds"

    id = Column(Integer, primary_key=True, autoincrement=True)
    grade_name = Column(String)
    max_moisture_pct = Column(Float, nullable=True)
    max_broken_pct = Column(Float, nullable=True)
    max_chalky_pct = Column(Float, nullable=True)
    max_foreign_matter_pct = Column(Float, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SalesOrderItems(Base):
    __tablename__ = "sales_order_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    sales_order_id = Column(Integer)
    inventory_item_id = Column(Integer)
    quantity_kg = Column(Float)
    price_per_kg = Column(Float)
    line_total = Column(Float, nullable=True)


class SalesOrders(Base):
    __tablename__ = "sales_orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    buyer_id = Column(Integer)
    order_date = Column(String)
    total_value = Column(Float, nullable=True)
    gst_amount = Column(Float, nullable=True)
    dispatch_date = Column(String, nullable=True)
    vehicle_number = Column(String, nullable=True)
    invoice_url = Column(String, nullable=True)
    eway_bill_ref = Column(String, nullable=True)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SpareParts(Base):
    __tablename__ = "spare_parts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    part_name = Column(String)
    part_number = Column(String, nullable=True)
    compatible_machine_type = Column(String, nullable=True)
    quantity_in_stock = Column(Integer)
    reorder_level = Column(Integer)
    unit_cost = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Suppliers(Base):
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    contact = Column(String, nullable=True)
    village = Column(String, nullable=True)
    district = Column(String, nullable=True)
    bank_account_number = Column(String, nullable=True)
    bank_ifsc = Column(String, nullable=True)
    bank_name = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class WorkOrderSpareParts(Base):
    __tablename__ = "work_order_spare_parts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    work_order_id = Column(Integer)
    spare_part_id = Column(Integer)
    quantity_used = Column(Integer)


