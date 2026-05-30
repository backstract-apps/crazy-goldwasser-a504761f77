from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_spare_parts(
    request: Request,
    db: Session,
):

    query = db.query(models.SpareParts)

    spare_parts_all = query.all()
    spare_parts_all = (
        [new_data.to_dict() for new_data in spare_parts_all]
        if spare_parts_all
        else spare_parts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spare_parts_all": spare_parts_all},
    }
    return res


async def get_paddy_lots(
    request: Request,
    db: Session,
):

    query = db.query(models.PaddyLots)

    paddy_lots_all = query.all()
    paddy_lots_all = (
        [new_data.to_dict() for new_data in paddy_lots_all]
        if paddy_lots_all
        else paddy_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"paddy_lots_all": paddy_lots_all},
    }
    return res


async def get_sales_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.SalesOrders)

    sales_orders_all = query.all()
    sales_orders_all = (
        [new_data.to_dict() for new_data in sales_orders_all]
        if sales_orders_all
        else sales_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_all": sales_orders_all},
    }
    return res


async def get_milling_batches(
    request: Request,
    db: Session,
):

    query = db.query(models.MillingBatches)

    milling_batches_all = query.all()
    milling_batches_all = (
        [new_data.to_dict() for new_data in milling_batches_all]
        if milling_batches_all
        else milling_batches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_batches_all": milling_batches_all},
    }
    return res


async def get_inventory_movements(
    request: Request,
    db: Session,
):

    query = db.query(models.InventoryMovements)

    inventory_movements_all = query.all()
    inventory_movements_all = (
        [new_data.to_dict() for new_data in inventory_movements_all]
        if inventory_movements_all
        else inventory_movements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_movements_all": inventory_movements_all},
    }
    return res


async def get_maintenance_work_orders(
    request: Request,
    db: Session,
):

    query = db.query(models.MaintenanceWorkOrders)

    maintenance_work_orders_all = query.all()
    maintenance_work_orders_all = (
        [new_data.to_dict() for new_data in maintenance_work_orders_all]
        if maintenance_work_orders_all
        else maintenance_work_orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maintenance_work_orders_all": maintenance_work_orders_all},
    }
    return res


async def get_inventory_items(
    request: Request,
    db: Session,
):

    query = db.query(models.InventoryItems)

    inventory_items_all = query.all()
    inventory_items_all = (
        [new_data.to_dict() for new_data in inventory_items_all]
        if inventory_items_all
        else inventory_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_all": inventory_items_all},
    }
    return res


async def get_godowns(
    request: Request,
    db: Session,
):

    query = db.query(models.Godowns)

    godowns_all = query.all()
    godowns_all = (
        [new_data.to_dict() for new_data in godowns_all] if godowns_all else godowns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"godowns_all": godowns_all},
    }
    return res


async def get_quality_tests(
    request: Request,
    db: Session,
):

    query = db.query(models.QualityTests)

    quality_tests_all = query.all()
    quality_tests_all = (
        [new_data.to_dict() for new_data in quality_tests_all]
        if quality_tests_all
        else quality_tests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_tests_all": quality_tests_all},
    }
    return res


async def get_buyers(
    request: Request,
    db: Session,
):

    query = db.query(models.Buyers)

    buyers_all = query.all()
    buyers_all = (
        [new_data.to_dict() for new_data in buyers_all] if buyers_all else buyers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"buyers_all": buyers_all},
    }
    return res


async def get_compliance_documents(
    request: Request,
    db: Session,
):

    query = db.query(models.ComplianceDocuments)

    compliance_documents_all = query.all()
    compliance_documents_all = (
        [new_data.to_dict() for new_data in compliance_documents_all]
        if compliance_documents_all
        else compliance_documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"compliance_documents_all": compliance_documents_all},
    }
    return res


async def get_batch_machine_assignments(
    request: Request,
    db: Session,
):

    query = db.query(models.BatchMachineAssignments)

    batch_machine_assignments_all = query.all()
    batch_machine_assignments_all = (
        [new_data.to_dict() for new_data in batch_machine_assignments_all]
        if batch_machine_assignments_all
        else batch_machine_assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"batch_machine_assignments_all": batch_machine_assignments_all},
    }
    return res


async def get_machines(
    request: Request,
    db: Session,
):

    query = db.query(models.Machines)

    machines_all = query.all()
    machines_all = (
        [new_data.to_dict() for new_data in machines_all]
        if machines_all
        else machines_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"machines_all": machines_all},
    }
    return res


async def get_suppliers(
    request: Request,
    db: Session,
):

    query = db.query(models.Suppliers)

    suppliers_all = query.all()
    suppliers_all = (
        [new_data.to_dict() for new_data in suppliers_all]
        if suppliers_all
        else suppliers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_all": suppliers_all},
    }
    return res


async def get_milling_costs(
    request: Request,
    db: Session,
):

    query = db.query(models.MillingCosts)

    milling_costs_all = query.all()
    milling_costs_all = (
        [new_data.to_dict() for new_data in milling_costs_all]
        if milling_costs_all
        else milling_costs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_costs_all": milling_costs_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_sales_order_items(
    request: Request,
    db: Session,
):

    query = db.query(models.SalesOrderItems)

    sales_order_items_all = query.all()
    sales_order_items_all = (
        [new_data.to_dict() for new_data in sales_order_items_all]
        if sales_order_items_all
        else sales_order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_order_items_all": sales_order_items_all},
    }
    return res


async def get_procurement_costs(
    request: Request,
    db: Session,
):

    query = db.query(models.ProcurementCosts)

    procurement_costs_all = query.all()
    procurement_costs_all = (
        [new_data.to_dict() for new_data in procurement_costs_all]
        if procurement_costs_all
        else procurement_costs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"procurement_costs_all": procurement_costs_all},
    }
    return res


async def get_quality_thresholds(
    request: Request,
    db: Session,
):

    query = db.query(models.QualityThresholds)

    quality_thresholds_all = query.all()
    quality_thresholds_all = (
        [new_data.to_dict() for new_data in quality_thresholds_all]
        if quality_thresholds_all
        else quality_thresholds_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_thresholds_all": quality_thresholds_all},
    }
    return res


async def get_work_order_spare_parts(
    request: Request,
    db: Session,
):

    query = db.query(models.WorkOrderSpareParts)

    work_order_spare_parts_all = query.all()
    work_order_spare_parts_all = (
        [new_data.to_dict() for new_data in work_order_spare_parts_all]
        if work_order_spare_parts_all
        else work_order_spare_parts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_order_spare_parts_all": work_order_spare_parts_all},
    }
    return res


async def get_spare_parts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SpareParts)
    query = query.filter(and_(models.SpareParts.id == id))

    spare_parts_one = query.first()

    spare_parts_one = (
        (
            spare_parts_one.to_dict()
            if hasattr(spare_parts_one, "to_dict")
            else vars(spare_parts_one)
        )
        if spare_parts_one
        else spare_parts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spare_parts_one": spare_parts_one},
    }
    return res


async def post_spare_parts(
    request: Request,
    db: Session,
    raw_data: schemas.PostSpareParts,
):
    part_name: str = raw_data.part_name
    part_number: str = raw_data.part_number
    compatible_machine_type: str = raw_data.compatible_machine_type
    quantity_in_stock: Union[int, float] = raw_data.quantity_in_stock
    reorder_level: Union[int, float] = raw_data.reorder_level
    unit_cost: float = raw_data.unit_cost
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "part_name": part_name,
        "unit_cost": unit_cost,
        "part_number": part_number,
        "created_at_dt": created_at_dt,
        "reorder_level": reorder_level,
        "updated_at_dt": updated_at_dt,
        "quantity_in_stock": quantity_in_stock,
        "compatible_machine_type": compatible_machine_type,
    }
    new_spare_parts = models.SpareParts(**record_to_be_added)
    db.add(new_spare_parts)
    db.commit()
    db.refresh(new_spare_parts)
    spare_parts_inserted_record = new_spare_parts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spare_parts_inserted_record": spare_parts_inserted_record},
    }
    return res


async def put_spare_parts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSparePartsId,
):
    id: str = raw_data.id
    part_name: str = raw_data.part_name
    part_number: str = raw_data.part_number
    compatible_machine_type: str = raw_data.compatible_machine_type
    quantity_in_stock: Union[int, float] = raw_data.quantity_in_stock
    reorder_level: Union[int, float] = raw_data.reorder_level
    unit_cost: float = raw_data.unit_cost
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.SpareParts)
    query = query.filter(and_(models.SpareParts.id == id))
    spare_parts_edited_record = query.first()

    if spare_parts_edited_record:
        for key, value in {
            "id": id,
            "part_name": part_name,
            "unit_cost": unit_cost,
            "part_number": part_number,
            "created_at_dt": created_at_dt,
            "reorder_level": reorder_level,
            "updated_at_dt": updated_at_dt,
            "quantity_in_stock": quantity_in_stock,
            "compatible_machine_type": compatible_machine_type,
        }.items():
            setattr(spare_parts_edited_record, key, value)

        db.commit()

        db.refresh(spare_parts_edited_record)

        spare_parts_edited_record = (
            spare_parts_edited_record.to_dict()
            if hasattr(spare_parts_edited_record, "to_dict")
            else vars(spare_parts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spare_parts_edited_record": spare_parts_edited_record},
    }
    return res


async def delete_spare_parts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SpareParts)
    query = query.filter(and_(models.SpareParts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        spare_parts_deleted = record_to_delete.to_dict()
    else:
        spare_parts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"spare_parts_deleted": spare_parts_deleted},
    }
    return res


async def get_by_product_revenues(
    request: Request,
    db: Session,
):

    query = db.query(models.ByProductRevenues)

    by_product_revenues_all = query.all()
    by_product_revenues_all = (
        [new_data.to_dict() for new_data in by_product_revenues_all]
        if by_product_revenues_all
        else by_product_revenues_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"by_product_revenues_all": by_product_revenues_all},
    }
    return res


async def get_paddy_lots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PaddyLots)
    query = query.filter(and_(models.PaddyLots.id == id))

    paddy_lots_one = query.first()

    paddy_lots_one = (
        (
            paddy_lots_one.to_dict()
            if hasattr(paddy_lots_one, "to_dict")
            else vars(paddy_lots_one)
        )
        if paddy_lots_one
        else paddy_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"paddy_lots_one": paddy_lots_one},
    }
    return res


async def post_paddy_lots(
    request: Request,
    db: Session,
    raw_data: schemas.PostPaddyLots,
):
    supplier_id: Union[int, float] = raw_data.supplier_id
    variety: str = raw_data.variety
    quantity_kg: float = raw_data.quantity_kg
    moisture_pct: float = raw_data.moisture_pct
    quality_grade: str = raw_data.quality_grade
    purchase_price_per_kg: float = raw_data.purchase_price_per_kg
    intake_date: str = convert_to_datetime(raw_data.intake_date)
    mandi_receipt_url: str = raw_data.mandi_receipt_url
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "variety": variety,
        "intake_date": intake_date,
        "quantity_kg": quantity_kg,
        "supplier_id": supplier_id,
        "moisture_pct": moisture_pct,
        "created_at_dt": created_at_dt,
        "quality_grade": quality_grade,
        "updated_at_dt": updated_at_dt,
        "mandi_receipt_url": mandi_receipt_url,
        "purchase_price_per_kg": purchase_price_per_kg,
    }
    new_paddy_lots = models.PaddyLots(**record_to_be_added)
    db.add(new_paddy_lots)
    db.commit()
    db.refresh(new_paddy_lots)
    paddy_lots_inserted_record = new_paddy_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"paddy_lots_inserted_record": paddy_lots_inserted_record},
    }
    return res


async def put_paddy_lots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaddyLotsId,
):
    id: str = raw_data.id
    supplier_id: Union[int, float] = raw_data.supplier_id
    variety: str = raw_data.variety
    quantity_kg: float = raw_data.quantity_kg
    moisture_pct: float = raw_data.moisture_pct
    quality_grade: str = raw_data.quality_grade
    purchase_price_per_kg: float = raw_data.purchase_price_per_kg
    intake_date: str = convert_to_datetime(raw_data.intake_date)
    mandi_receipt_url: str = raw_data.mandi_receipt_url
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PaddyLots)
    query = query.filter(and_(models.PaddyLots.id == id))
    paddy_lots_edited_record = query.first()

    if paddy_lots_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "variety": variety,
            "intake_date": intake_date,
            "quantity_kg": quantity_kg,
            "supplier_id": supplier_id,
            "moisture_pct": moisture_pct,
            "created_at_dt": created_at_dt,
            "quality_grade": quality_grade,
            "updated_at_dt": updated_at_dt,
            "mandi_receipt_url": mandi_receipt_url,
            "purchase_price_per_kg": purchase_price_per_kg,
        }.items():
            setattr(paddy_lots_edited_record, key, value)

        db.commit()

        db.refresh(paddy_lots_edited_record)

        paddy_lots_edited_record = (
            paddy_lots_edited_record.to_dict()
            if hasattr(paddy_lots_edited_record, "to_dict")
            else vars(paddy_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"paddy_lots_edited_record": paddy_lots_edited_record},
    }
    return res


async def delete_paddy_lots_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PaddyLots)
    query = query.filter(and_(models.PaddyLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        paddy_lots_deleted = record_to_delete.to_dict()
    else:
        paddy_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"paddy_lots_deleted": paddy_lots_deleted},
    }
    return res


async def get_sales_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))

    sales_orders_one = query.first()

    sales_orders_one = (
        (
            sales_orders_one.to_dict()
            if hasattr(sales_orders_one, "to_dict")
            else vars(sales_orders_one)
        )
        if sales_orders_one
        else sales_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_one": sales_orders_one},
    }
    return res


async def post_sales_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostSalesOrders,
):
    buyer_id: Union[int, float] = raw_data.buyer_id
    order_date: str = convert_to_datetime(raw_data.order_date)
    total_value: float = raw_data.total_value
    gst_amount: float = raw_data.gst_amount
    dispatch_date: str = convert_to_datetime(raw_data.dispatch_date)
    vehicle_number: str = raw_data.vehicle_number
    invoice_url: str = raw_data.invoice_url
    eway_bill_ref: str = raw_data.eway_bill_ref
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "buyer_id": buyer_id,
        "gst_amount": gst_amount,
        "order_date": order_date,
        "invoice_url": invoice_url,
        "total_value": total_value,
        "created_at_dt": created_at_dt,
        "dispatch_date": dispatch_date,
        "eway_bill_ref": eway_bill_ref,
        "updated_at_dt": updated_at_dt,
        "vehicle_number": vehicle_number,
    }
    new_sales_orders = models.SalesOrders(**record_to_be_added)
    db.add(new_sales_orders)
    db.commit()
    db.refresh(new_sales_orders)
    sales_orders_inserted_record = new_sales_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_inserted_record": sales_orders_inserted_record},
    }
    return res


async def put_sales_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSalesOrdersId,
):
    id: str = raw_data.id
    buyer_id: Union[int, float] = raw_data.buyer_id
    order_date: str = convert_to_datetime(raw_data.order_date)
    total_value: float = raw_data.total_value
    gst_amount: float = raw_data.gst_amount
    dispatch_date: str = convert_to_datetime(raw_data.dispatch_date)
    vehicle_number: str = raw_data.vehicle_number
    invoice_url: str = raw_data.invoice_url
    eway_bill_ref: str = raw_data.eway_bill_ref
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))
    sales_orders_edited_record = query.first()

    if sales_orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "buyer_id": buyer_id,
            "gst_amount": gst_amount,
            "order_date": order_date,
            "invoice_url": invoice_url,
            "total_value": total_value,
            "created_at_dt": created_at_dt,
            "dispatch_date": dispatch_date,
            "eway_bill_ref": eway_bill_ref,
            "updated_at_dt": updated_at_dt,
            "vehicle_number": vehicle_number,
        }.items():
            setattr(sales_orders_edited_record, key, value)

        db.commit()

        db.refresh(sales_orders_edited_record)

        sales_orders_edited_record = (
            sales_orders_edited_record.to_dict()
            if hasattr(sales_orders_edited_record, "to_dict")
            else vars(sales_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_edited_record": sales_orders_edited_record},
    }
    return res


async def delete_sales_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SalesOrders)
    query = query.filter(and_(models.SalesOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sales_orders_deleted = record_to_delete.to_dict()
    else:
        sales_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_orders_deleted": sales_orders_deleted},
    }
    return res


async def get_milling_batches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MillingBatches)
    query = query.filter(and_(models.MillingBatches.id == id))

    milling_batches_one = query.first()

    milling_batches_one = (
        (
            milling_batches_one.to_dict()
            if hasattr(milling_batches_one, "to_dict")
            else vars(milling_batches_one)
        )
        if milling_batches_one
        else milling_batches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_batches_one": milling_batches_one},
    }
    return res


async def post_milling_batches(
    request: Request,
    db: Session,
    raw_data: schemas.PostMillingBatches,
):
    lot_id: Union[int, float] = raw_data.lot_id
    operator_id: Union[int, float] = raw_data.operator_id
    shift: str = raw_data.shift
    input_kg: float = raw_data.input_kg
    head_rice_kg: float = raw_data.head_rice_kg
    bran_kg: float = raw_data.bran_kg
    husk_kg: float = raw_data.husk_kg
    broken_kg: float = raw_data.broken_kg
    head_rice_recovery_pct: float = raw_data.head_rice_recovery_pct
    status: str = raw_data.status
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "shift": shift,
        "lot_id": lot_id,
        "status": status,
        "bran_kg": bran_kg,
        "husk_kg": husk_kg,
        "input_kg": input_kg,
        "broken_kg": broken_kg,
        "end_time_dt": end_time_dt,
        "operator_id": operator_id,
        "head_rice_kg": head_rice_kg,
        "created_at_dt": created_at_dt,
        "start_time_dt": start_time_dt,
        "updated_at_dt": updated_at_dt,
        "head_rice_recovery_pct": head_rice_recovery_pct,
    }
    new_milling_batches = models.MillingBatches(**record_to_be_added)
    db.add(new_milling_batches)
    db.commit()
    db.refresh(new_milling_batches)
    milling_batches_inserted_record = new_milling_batches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_batches_inserted_record": milling_batches_inserted_record},
    }
    return res


async def put_milling_batches_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMillingBatchesId,
):
    id: str = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    operator_id: Union[int, float] = raw_data.operator_id
    shift: str = raw_data.shift
    input_kg: float = raw_data.input_kg
    head_rice_kg: float = raw_data.head_rice_kg
    bran_kg: float = raw_data.bran_kg
    husk_kg: float = raw_data.husk_kg
    broken_kg: float = raw_data.broken_kg
    head_rice_recovery_pct: float = raw_data.head_rice_recovery_pct
    status: str = raw_data.status
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    end_time_dt: str = convert_to_datetime(raw_data.end_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.MillingBatches)
    query = query.filter(and_(models.MillingBatches.id == id))
    milling_batches_edited_record = query.first()

    if milling_batches_edited_record:
        for key, value in {
            "id": id,
            "shift": shift,
            "lot_id": lot_id,
            "status": status,
            "bran_kg": bran_kg,
            "husk_kg": husk_kg,
            "input_kg": input_kg,
            "broken_kg": broken_kg,
            "end_time_dt": end_time_dt,
            "operator_id": operator_id,
            "head_rice_kg": head_rice_kg,
            "created_at_dt": created_at_dt,
            "start_time_dt": start_time_dt,
            "updated_at_dt": updated_at_dt,
            "head_rice_recovery_pct": head_rice_recovery_pct,
        }.items():
            setattr(milling_batches_edited_record, key, value)

        db.commit()

        db.refresh(milling_batches_edited_record)

        milling_batches_edited_record = (
            milling_batches_edited_record.to_dict()
            if hasattr(milling_batches_edited_record, "to_dict")
            else vars(milling_batches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_batches_edited_record": milling_batches_edited_record},
    }
    return res


async def delete_milling_batches_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MillingBatches)
    query = query.filter(and_(models.MillingBatches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        milling_batches_deleted = record_to_delete.to_dict()
    else:
        milling_batches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_batches_deleted": milling_batches_deleted},
    }
    return res


async def get_inventory_movements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InventoryMovements)
    query = query.filter(and_(models.InventoryMovements.id == id))

    inventory_movements_one = query.first()

    inventory_movements_one = (
        (
            inventory_movements_one.to_dict()
            if hasattr(inventory_movements_one, "to_dict")
            else vars(inventory_movements_one)
        )
        if inventory_movements_one
        else inventory_movements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_movements_one": inventory_movements_one},
    }
    return res


async def post_inventory_movements(
    request: Request,
    db: Session,
    raw_data: schemas.PostInventoryMovements,
):
    inventory_item_id: Union[int, float] = raw_data.inventory_item_id
    movement_type: str = raw_data.movement_type
    reference_type: str = raw_data.reference_type
    reference_id: Union[int, float] = raw_data.reference_id
    quantity_kg: float = raw_data.quantity_kg
    movement_dt: str = convert_to_datetime(raw_data.movement_dt)
    notes: str = raw_data.notes

    record_to_be_added = {
        "notes": notes,
        "movement_dt": movement_dt,
        "quantity_kg": quantity_kg,
        "reference_id": reference_id,
        "movement_type": movement_type,
        "reference_type": reference_type,
        "inventory_item_id": inventory_item_id,
    }
    new_inventory_movements = models.InventoryMovements(**record_to_be_added)
    db.add(new_inventory_movements)
    db.commit()
    db.refresh(new_inventory_movements)
    inventory_movements_inserted_record = new_inventory_movements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "inventory_movements_inserted_record": inventory_movements_inserted_record
        },
    }
    return res


async def put_inventory_movements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutInventoryMovementsId,
):
    id: str = raw_data.id
    inventory_item_id: Union[int, float] = raw_data.inventory_item_id
    movement_type: str = raw_data.movement_type
    reference_type: str = raw_data.reference_type
    reference_id: Union[int, float] = raw_data.reference_id
    quantity_kg: float = raw_data.quantity_kg
    movement_dt: str = convert_to_datetime(raw_data.movement_dt)
    notes: str = raw_data.notes

    query = db.query(models.InventoryMovements)
    query = query.filter(and_(models.InventoryMovements.id == id))
    inventory_movements_edited_record = query.first()

    if inventory_movements_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "movement_dt": movement_dt,
            "quantity_kg": quantity_kg,
            "reference_id": reference_id,
            "movement_type": movement_type,
            "reference_type": reference_type,
            "inventory_item_id": inventory_item_id,
        }.items():
            setattr(inventory_movements_edited_record, key, value)

        db.commit()

        db.refresh(inventory_movements_edited_record)

        inventory_movements_edited_record = (
            inventory_movements_edited_record.to_dict()
            if hasattr(inventory_movements_edited_record, "to_dict")
            else vars(inventory_movements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "inventory_movements_edited_record": inventory_movements_edited_record
        },
    }
    return res


async def delete_inventory_movements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InventoryMovements)
    query = query.filter(and_(models.InventoryMovements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_movements_deleted = record_to_delete.to_dict()
    else:
        inventory_movements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_movements_deleted": inventory_movements_deleted},
    }
    return res


async def get_maintenance_work_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MaintenanceWorkOrders)
    query = query.filter(and_(models.MaintenanceWorkOrders.id == id))

    maintenance_work_orders_one = query.first()

    maintenance_work_orders_one = (
        (
            maintenance_work_orders_one.to_dict()
            if hasattr(maintenance_work_orders_one, "to_dict")
            else vars(maintenance_work_orders_one)
        )
        if maintenance_work_orders_one
        else maintenance_work_orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maintenance_work_orders_one": maintenance_work_orders_one},
    }
    return res


async def post_maintenance_work_orders(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaintenanceWorkOrders,
):
    machine_id: Union[int, float] = raw_data.machine_id
    raised_by_id: Union[int, float] = raw_data.raised_by_id
    closed_by_id: Union[int, float] = raw_data.closed_by_id
    work_order_type: str = raw_data.work_order_type
    description: str = raw_data.description
    status: str = raw_data.status
    raised_at_dt: str = convert_to_datetime(raw_data.raised_at_dt)
    closed_at_dt: str = convert_to_datetime(raw_data.closed_at_dt)
    cost: float = raw_data.cost
    notes: str = raw_data.notes

    record_to_be_added = {
        "cost": cost,
        "notes": notes,
        "status": status,
        "machine_id": machine_id,
        "description": description,
        "closed_at_dt": closed_at_dt,
        "closed_by_id": closed_by_id,
        "raised_at_dt": raised_at_dt,
        "raised_by_id": raised_by_id,
        "work_order_type": work_order_type,
    }
    new_maintenance_work_orders = models.MaintenanceWorkOrders(**record_to_be_added)
    db.add(new_maintenance_work_orders)
    db.commit()
    db.refresh(new_maintenance_work_orders)
    maintenance_work_orders_inserted_record = new_maintenance_work_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "maintenance_work_orders_inserted_record": maintenance_work_orders_inserted_record
        },
    }
    return res


async def put_maintenance_work_orders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaintenanceWorkOrdersId,
):
    id: str = raw_data.id
    machine_id: Union[int, float] = raw_data.machine_id
    raised_by_id: Union[int, float] = raw_data.raised_by_id
    closed_by_id: Union[int, float] = raw_data.closed_by_id
    work_order_type: str = raw_data.work_order_type
    description: str = raw_data.description
    status: str = raw_data.status
    raised_at_dt: str = convert_to_datetime(raw_data.raised_at_dt)
    closed_at_dt: str = convert_to_datetime(raw_data.closed_at_dt)
    cost: float = raw_data.cost
    notes: str = raw_data.notes

    query = db.query(models.MaintenanceWorkOrders)
    query = query.filter(and_(models.MaintenanceWorkOrders.id == id))
    maintenance_work_orders_edited_record = query.first()

    if maintenance_work_orders_edited_record:
        for key, value in {
            "id": id,
            "cost": cost,
            "notes": notes,
            "status": status,
            "machine_id": machine_id,
            "description": description,
            "closed_at_dt": closed_at_dt,
            "closed_by_id": closed_by_id,
            "raised_at_dt": raised_at_dt,
            "raised_by_id": raised_by_id,
            "work_order_type": work_order_type,
        }.items():
            setattr(maintenance_work_orders_edited_record, key, value)

        db.commit()

        db.refresh(maintenance_work_orders_edited_record)

        maintenance_work_orders_edited_record = (
            maintenance_work_orders_edited_record.to_dict()
            if hasattr(maintenance_work_orders_edited_record, "to_dict")
            else vars(maintenance_work_orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "maintenance_work_orders_edited_record": maintenance_work_orders_edited_record
        },
    }
    return res


async def delete_maintenance_work_orders_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MaintenanceWorkOrders)
    query = query.filter(and_(models.MaintenanceWorkOrders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        maintenance_work_orders_deleted = record_to_delete.to_dict()
    else:
        maintenance_work_orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"maintenance_work_orders_deleted": maintenance_work_orders_deleted},
    }
    return res


async def get_inventory_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    inventory_items_one = query.first()

    inventory_items_one = (
        (
            inventory_items_one.to_dict()
            if hasattr(inventory_items_one, "to_dict")
            else vars(inventory_items_one)
        )
        if inventory_items_one
        else inventory_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_one": inventory_items_one},
    }
    return res


async def post_inventory_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostInventoryItems,
):
    item_type: str = raw_data.item_type
    variety: str = raw_data.variety
    grade: str = raw_data.grade
    godown_id: Union[int, float] = raw_data.godown_id
    quantity_kg: float = raw_data.quantity_kg
    unit_cost: float = raw_data.unit_cost
    low_stock_threshold_kg: float = raw_data.low_stock_threshold_kg
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "grade": grade,
        "variety": variety,
        "godown_id": godown_id,
        "item_type": item_type,
        "unit_cost": unit_cost,
        "quantity_kg": quantity_kg,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "low_stock_threshold_kg": low_stock_threshold_kg,
    }
    new_inventory_items = models.InventoryItems(**record_to_be_added)
    db.add(new_inventory_items)
    db.commit()
    db.refresh(new_inventory_items)
    inventory_items_inserted_record = new_inventory_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_inserted_record": inventory_items_inserted_record},
    }
    return res


async def put_inventory_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutInventoryItemsId,
):
    id: str = raw_data.id
    item_type: str = raw_data.item_type
    variety: str = raw_data.variety
    grade: str = raw_data.grade
    godown_id: Union[int, float] = raw_data.godown_id
    quantity_kg: float = raw_data.quantity_kg
    unit_cost: float = raw_data.unit_cost
    low_stock_threshold_kg: float = raw_data.low_stock_threshold_kg
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))
    inventory_items_edited_record = query.first()

    if inventory_items_edited_record:
        for key, value in {
            "id": id,
            "grade": grade,
            "variety": variety,
            "godown_id": godown_id,
            "item_type": item_type,
            "unit_cost": unit_cost,
            "quantity_kg": quantity_kg,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "low_stock_threshold_kg": low_stock_threshold_kg,
        }.items():
            setattr(inventory_items_edited_record, key, value)

        db.commit()

        db.refresh(inventory_items_edited_record)

        inventory_items_edited_record = (
            inventory_items_edited_record.to_dict()
            if hasattr(inventory_items_edited_record, "to_dict")
            else vars(inventory_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_edited_record": inventory_items_edited_record},
    }
    return res


async def delete_inventory_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InventoryItems)
    query = query.filter(and_(models.InventoryItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_items_deleted = record_to_delete.to_dict()
    else:
        inventory_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_items_deleted": inventory_items_deleted},
    }
    return res


async def get_by_product_revenues_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ByProductRevenues)
    query = query.filter(and_(models.ByProductRevenues.id == id))

    by_product_revenues_one = query.first()

    by_product_revenues_one = (
        (
            by_product_revenues_one.to_dict()
            if hasattr(by_product_revenues_one, "to_dict")
            else vars(by_product_revenues_one)
        )
        if by_product_revenues_one
        else by_product_revenues_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"by_product_revenues_one": by_product_revenues_one},
    }
    return res


async def post_by_product_revenues(
    request: Request,
    db: Session,
    raw_data: schemas.PostByProductRevenues,
):
    batch_id: Union[int, float] = raw_data.batch_id
    by_product_type: str = raw_data.by_product_type
    quantity_kg: float = raw_data.quantity_kg
    price_per_kg: float = raw_data.price_per_kg
    total_revenue: float = raw_data.total_revenue
    sale_date: str = convert_to_datetime(raw_data.sale_date)
    buyer_name: str = raw_data.buyer_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "batch_id": batch_id,
        "sale_date": sale_date,
        "buyer_name": buyer_name,
        "quantity_kg": quantity_kg,
        "price_per_kg": price_per_kg,
        "created_at_dt": created_at_dt,
        "total_revenue": total_revenue,
        "by_product_type": by_product_type,
    }
    new_by_product_revenues = models.ByProductRevenues(**record_to_be_added)
    db.add(new_by_product_revenues)
    db.commit()
    db.refresh(new_by_product_revenues)
    by_product_revenues_inserted_record = new_by_product_revenues.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "by_product_revenues_inserted_record": by_product_revenues_inserted_record
        },
    }
    return res


async def put_by_product_revenues_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutByProductRevenuesId,
):
    id: str = raw_data.id
    batch_id: Union[int, float] = raw_data.batch_id
    by_product_type: str = raw_data.by_product_type
    quantity_kg: float = raw_data.quantity_kg
    price_per_kg: float = raw_data.price_per_kg
    total_revenue: float = raw_data.total_revenue
    sale_date: str = convert_to_datetime(raw_data.sale_date)
    buyer_name: str = raw_data.buyer_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ByProductRevenues)
    query = query.filter(and_(models.ByProductRevenues.id == id))
    by_product_revenues_edited_record = query.first()

    if by_product_revenues_edited_record:
        for key, value in {
            "id": id,
            "batch_id": batch_id,
            "sale_date": sale_date,
            "buyer_name": buyer_name,
            "quantity_kg": quantity_kg,
            "price_per_kg": price_per_kg,
            "created_at_dt": created_at_dt,
            "total_revenue": total_revenue,
            "by_product_type": by_product_type,
        }.items():
            setattr(by_product_revenues_edited_record, key, value)

        db.commit()

        db.refresh(by_product_revenues_edited_record)

        by_product_revenues_edited_record = (
            by_product_revenues_edited_record.to_dict()
            if hasattr(by_product_revenues_edited_record, "to_dict")
            else vars(by_product_revenues_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "by_product_revenues_edited_record": by_product_revenues_edited_record
        },
    }
    return res


async def delete_by_product_revenues_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ByProductRevenues)
    query = query.filter(and_(models.ByProductRevenues.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        by_product_revenues_deleted = record_to_delete.to_dict()
    else:
        by_product_revenues_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"by_product_revenues_deleted": by_product_revenues_deleted},
    }
    return res


async def get_godowns_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Godowns)
    query = query.filter(and_(models.Godowns.id == id))

    godowns_one = query.first()

    godowns_one = (
        (
            godowns_one.to_dict()
            if hasattr(godowns_one, "to_dict")
            else vars(godowns_one)
        )
        if godowns_one
        else godowns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"godowns_one": godowns_one},
    }
    return res


async def post_godowns(
    request: Request,
    db: Session,
    raw_data: schemas.PostGodowns,
):
    name: str = raw_data.name
    location: str = raw_data.location
    capacity_kg: float = raw_data.capacity_kg
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "location": location,
        "capacity_kg": capacity_kg,
        "created_at_dt": created_at_dt,
    }
    new_godowns = models.Godowns(**record_to_be_added)
    db.add(new_godowns)
    db.commit()
    db.refresh(new_godowns)
    godowns_inserted_record = new_godowns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"godowns_inserted_record": godowns_inserted_record},
    }
    return res


async def put_godowns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGodownsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    location: str = raw_data.location
    capacity_kg: float = raw_data.capacity_kg
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Godowns)
    query = query.filter(and_(models.Godowns.id == id))
    godowns_edited_record = query.first()

    if godowns_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "location": location,
            "capacity_kg": capacity_kg,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(godowns_edited_record, key, value)

        db.commit()

        db.refresh(godowns_edited_record)

        godowns_edited_record = (
            godowns_edited_record.to_dict()
            if hasattr(godowns_edited_record, "to_dict")
            else vars(godowns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"godowns_edited_record": godowns_edited_record},
    }
    return res


async def delete_godowns_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Godowns)
    query = query.filter(and_(models.Godowns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        godowns_deleted = record_to_delete.to_dict()
    else:
        godowns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"godowns_deleted": godowns_deleted},
    }
    return res


async def get_compliance_documents_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ComplianceDocuments)
    query = query.filter(and_(models.ComplianceDocuments.id == id))

    compliance_documents_one = query.first()

    compliance_documents_one = (
        (
            compliance_documents_one.to_dict()
            if hasattr(compliance_documents_one, "to_dict")
            else vars(compliance_documents_one)
        )
        if compliance_documents_one
        else compliance_documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"compliance_documents_one": compliance_documents_one},
    }
    return res


async def post_compliance_documents(
    request: Request,
    db: Session,
    raw_data: schemas.PostComplianceDocuments,
):
    document_type: str = raw_data.document_type
    lot_id: Union[int, float] = raw_data.lot_id
    sales_order_id: Union[int, float] = raw_data.sales_order_id
    file_url: str = raw_data.file_url
    reference_number: str = raw_data.reference_number
    issued_date: str = convert_to_datetime(raw_data.issued_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    uploaded_by_id: Union[int, float] = raw_data.uploaded_by_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "lot_id": lot_id,
        "file_url": file_url,
        "expiry_date": expiry_date,
        "issued_date": issued_date,
        "created_at_dt": created_at_dt,
        "document_type": document_type,
        "sales_order_id": sales_order_id,
        "uploaded_by_id": uploaded_by_id,
        "reference_number": reference_number,
    }
    new_compliance_documents = models.ComplianceDocuments(**record_to_be_added)
    db.add(new_compliance_documents)
    db.commit()
    db.refresh(new_compliance_documents)
    compliance_documents_inserted_record = new_compliance_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "compliance_documents_inserted_record": compliance_documents_inserted_record
        },
    }
    return res


async def put_compliance_documents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutComplianceDocumentsId,
):
    id: str = raw_data.id
    document_type: str = raw_data.document_type
    lot_id: Union[int, float] = raw_data.lot_id
    sales_order_id: Union[int, float] = raw_data.sales_order_id
    file_url: str = raw_data.file_url
    reference_number: str = raw_data.reference_number
    issued_date: str = convert_to_datetime(raw_data.issued_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    uploaded_by_id: Union[int, float] = raw_data.uploaded_by_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ComplianceDocuments)
    query = query.filter(and_(models.ComplianceDocuments.id == id))
    compliance_documents_edited_record = query.first()

    if compliance_documents_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "file_url": file_url,
            "expiry_date": expiry_date,
            "issued_date": issued_date,
            "created_at_dt": created_at_dt,
            "document_type": document_type,
            "sales_order_id": sales_order_id,
            "uploaded_by_id": uploaded_by_id,
            "reference_number": reference_number,
        }.items():
            setattr(compliance_documents_edited_record, key, value)

        db.commit()

        db.refresh(compliance_documents_edited_record)

        compliance_documents_edited_record = (
            compliance_documents_edited_record.to_dict()
            if hasattr(compliance_documents_edited_record, "to_dict")
            else vars(compliance_documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "compliance_documents_edited_record": compliance_documents_edited_record
        },
    }
    return res


async def delete_compliance_documents_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ComplianceDocuments)
    query = query.filter(and_(models.ComplianceDocuments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        compliance_documents_deleted = record_to_delete.to_dict()
    else:
        compliance_documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"compliance_documents_deleted": compliance_documents_deleted},
    }
    return res


async def get_buyers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Buyers)
    query = query.filter(and_(models.Buyers.id == id))

    buyers_one = query.first()

    buyers_one = (
        (buyers_one.to_dict() if hasattr(buyers_one, "to_dict") else vars(buyers_one))
        if buyers_one
        else buyers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"buyers_one": buyers_one},
    }
    return res


async def post_buyers(
    request: Request,
    db: Session,
    raw_data: schemas.PostBuyers,
):
    name: str = raw_data.name
    gstin: str = raw_data.gstin
    contact: str = raw_data.contact
    email: str = raw_data.email
    address: str = raw_data.address
    credit_limit: float = raw_data.credit_limit
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "gstin": gstin,
        "address": address,
        "contact": contact,
        "credit_limit": credit_limit,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_buyers = models.Buyers(**record_to_be_added)
    db.add(new_buyers)
    db.commit()
    db.refresh(new_buyers)
    buyers_inserted_record = new_buyers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"buyers_inserted_record": buyers_inserted_record},
    }
    return res


async def put_buyers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBuyersId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    gstin: str = raw_data.gstin
    contact: str = raw_data.contact
    email: str = raw_data.email
    address: str = raw_data.address
    credit_limit: float = raw_data.credit_limit
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Buyers)
    query = query.filter(and_(models.Buyers.id == id))
    buyers_edited_record = query.first()

    if buyers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "gstin": gstin,
            "address": address,
            "contact": contact,
            "credit_limit": credit_limit,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(buyers_edited_record, key, value)

        db.commit()

        db.refresh(buyers_edited_record)

        buyers_edited_record = (
            buyers_edited_record.to_dict()
            if hasattr(buyers_edited_record, "to_dict")
            else vars(buyers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"buyers_edited_record": buyers_edited_record},
    }
    return res


async def delete_buyers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Buyers)
    query = query.filter(and_(models.Buyers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        buyers_deleted = record_to_delete.to_dict()
    else:
        buyers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"buyers_deleted": buyers_deleted},
    }
    return res


async def get_batch_machine_assignments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.BatchMachineAssignments)
    query = query.filter(and_(models.BatchMachineAssignments.id == id))

    batch_machine_assignments_one = query.first()

    batch_machine_assignments_one = (
        (
            batch_machine_assignments_one.to_dict()
            if hasattr(batch_machine_assignments_one, "to_dict")
            else vars(batch_machine_assignments_one)
        )
        if batch_machine_assignments_one
        else batch_machine_assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"batch_machine_assignments_one": batch_machine_assignments_one},
    }
    return res


async def post_batch_machine_assignments(
    request: Request,
    db: Session,
    raw_data: schemas.PostBatchMachineAssignments,
):
    batch_id: Union[int, float] = raw_data.batch_id
    machine_id: Union[int, float] = raw_data.machine_id
    assigned_at_dt: str = convert_to_datetime(raw_data.assigned_at_dt)

    record_to_be_added = {
        "batch_id": batch_id,
        "machine_id": machine_id,
        "assigned_at_dt": assigned_at_dt,
    }
    new_batch_machine_assignments = models.BatchMachineAssignments(**record_to_be_added)
    db.add(new_batch_machine_assignments)
    db.commit()
    db.refresh(new_batch_machine_assignments)
    batch_machine_assignments_inserted_record = new_batch_machine_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "batch_machine_assignments_inserted_record": batch_machine_assignments_inserted_record
        },
    }
    return res


async def put_batch_machine_assignments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBatchMachineAssignmentsId,
):
    id: str = raw_data.id
    batch_id: Union[int, float] = raw_data.batch_id
    machine_id: Union[int, float] = raw_data.machine_id
    assigned_at_dt: str = convert_to_datetime(raw_data.assigned_at_dt)

    query = db.query(models.BatchMachineAssignments)
    query = query.filter(and_(models.BatchMachineAssignments.id == id))
    batch_machine_assignments_edited_record = query.first()

    if batch_machine_assignments_edited_record:
        for key, value in {
            "id": id,
            "batch_id": batch_id,
            "machine_id": machine_id,
            "assigned_at_dt": assigned_at_dt,
        }.items():
            setattr(batch_machine_assignments_edited_record, key, value)

        db.commit()

        db.refresh(batch_machine_assignments_edited_record)

        batch_machine_assignments_edited_record = (
            batch_machine_assignments_edited_record.to_dict()
            if hasattr(batch_machine_assignments_edited_record, "to_dict")
            else vars(batch_machine_assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "batch_machine_assignments_edited_record": batch_machine_assignments_edited_record
        },
    }
    return res


async def delete_batch_machine_assignments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.BatchMachineAssignments)
    query = query.filter(and_(models.BatchMachineAssignments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        batch_machine_assignments_deleted = record_to_delete.to_dict()
    else:
        batch_machine_assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "batch_machine_assignments_deleted": batch_machine_assignments_deleted
        },
    }
    return res


async def get_quality_tests_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.QualityTests)
    query = query.filter(and_(models.QualityTests.id == id))

    quality_tests_one = query.first()

    quality_tests_one = (
        (
            quality_tests_one.to_dict()
            if hasattr(quality_tests_one, "to_dict")
            else vars(quality_tests_one)
        )
        if quality_tests_one
        else quality_tests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_tests_one": quality_tests_one},
    }
    return res


async def post_quality_tests(
    request: Request,
    db: Session,
    raw_data: schemas.PostQualityTests,
):
    lot_id: Union[int, float] = raw_data.lot_id
    batch_id: Union[int, float] = raw_data.batch_id
    tested_by_id: Union[int, float] = raw_data.tested_by_id
    moisture_pct: float = raw_data.moisture_pct
    broken_pct: float = raw_data.broken_pct
    chalky_pct: float = raw_data.chalky_pct
    foreign_matter_pct: float = raw_data.foreign_matter_pct
    assigned_grade: str = raw_data.assigned_grade
    is_compliant: Union[int, float] = raw_data.is_compliant
    certificate_url: str = raw_data.certificate_url
    test_date_dt: str = convert_to_datetime(raw_data.test_date_dt)
    notes: str = raw_data.notes

    record_to_be_added = {
        "notes": notes,
        "lot_id": lot_id,
        "batch_id": batch_id,
        "broken_pct": broken_pct,
        "chalky_pct": chalky_pct,
        "is_compliant": is_compliant,
        "moisture_pct": moisture_pct,
        "test_date_dt": test_date_dt,
        "tested_by_id": tested_by_id,
        "assigned_grade": assigned_grade,
        "certificate_url": certificate_url,
        "foreign_matter_pct": foreign_matter_pct,
    }
    new_quality_tests = models.QualityTests(**record_to_be_added)
    db.add(new_quality_tests)
    db.commit()
    db.refresh(new_quality_tests)
    quality_tests_inserted_record = new_quality_tests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_tests_inserted_record": quality_tests_inserted_record},
    }
    return res


async def put_quality_tests_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutQualityTestsId,
):
    id: str = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    batch_id: Union[int, float] = raw_data.batch_id
    tested_by_id: Union[int, float] = raw_data.tested_by_id
    moisture_pct: float = raw_data.moisture_pct
    broken_pct: float = raw_data.broken_pct
    chalky_pct: float = raw_data.chalky_pct
    foreign_matter_pct: float = raw_data.foreign_matter_pct
    assigned_grade: str = raw_data.assigned_grade
    is_compliant: Union[int, float] = raw_data.is_compliant
    certificate_url: str = raw_data.certificate_url
    test_date_dt: str = convert_to_datetime(raw_data.test_date_dt)
    notes: str = raw_data.notes

    query = db.query(models.QualityTests)
    query = query.filter(and_(models.QualityTests.id == id))
    quality_tests_edited_record = query.first()

    if quality_tests_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "lot_id": lot_id,
            "batch_id": batch_id,
            "broken_pct": broken_pct,
            "chalky_pct": chalky_pct,
            "is_compliant": is_compliant,
            "moisture_pct": moisture_pct,
            "test_date_dt": test_date_dt,
            "tested_by_id": tested_by_id,
            "assigned_grade": assigned_grade,
            "certificate_url": certificate_url,
            "foreign_matter_pct": foreign_matter_pct,
        }.items():
            setattr(quality_tests_edited_record, key, value)

        db.commit()

        db.refresh(quality_tests_edited_record)

        quality_tests_edited_record = (
            quality_tests_edited_record.to_dict()
            if hasattr(quality_tests_edited_record, "to_dict")
            else vars(quality_tests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_tests_edited_record": quality_tests_edited_record},
    }
    return res


async def delete_quality_tests_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.QualityTests)
    query = query.filter(and_(models.QualityTests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        quality_tests_deleted = record_to_delete.to_dict()
    else:
        quality_tests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_tests_deleted": quality_tests_deleted},
    }
    return res


async def get_machines_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Machines)
    query = query.filter(and_(models.Machines.id == id))

    machines_one = query.first()

    machines_one = (
        (
            machines_one.to_dict()
            if hasattr(machines_one, "to_dict")
            else vars(machines_one)
        )
        if machines_one
        else machines_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"machines_one": machines_one},
    }
    return res


async def post_machines(
    request: Request,
    db: Session,
    raw_data: schemas.PostMachines,
):
    name: str = raw_data.name
    machine_type: str = raw_data.machine_type
    status: str = raw_data.status
    running_hours_total: float = raw_data.running_hours_total
    last_service_date: str = convert_to_datetime(raw_data.last_service_date)
    next_service_due_hours: float = raw_data.next_service_due_hours
    purchase_date: str = convert_to_datetime(raw_data.purchase_date)
    model_number: str = raw_data.model_number
    manufacturer: str = raw_data.manufacturer
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "status": status,
        "machine_type": machine_type,
        "manufacturer": manufacturer,
        "model_number": model_number,
        "created_at_dt": created_at_dt,
        "purchase_date": purchase_date,
        "updated_at_dt": updated_at_dt,
        "last_service_date": last_service_date,
        "running_hours_total": running_hours_total,
        "next_service_due_hours": next_service_due_hours,
    }
    new_machines = models.Machines(**record_to_be_added)
    db.add(new_machines)
    db.commit()
    db.refresh(new_machines)
    machines_inserted_record = new_machines.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"machines_inserted_record": machines_inserted_record},
    }
    return res


async def put_machines_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMachinesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    machine_type: str = raw_data.machine_type
    status: str = raw_data.status
    running_hours_total: float = raw_data.running_hours_total
    last_service_date: str = convert_to_datetime(raw_data.last_service_date)
    next_service_due_hours: float = raw_data.next_service_due_hours
    purchase_date: str = convert_to_datetime(raw_data.purchase_date)
    model_number: str = raw_data.model_number
    manufacturer: str = raw_data.manufacturer
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Machines)
    query = query.filter(and_(models.Machines.id == id))
    machines_edited_record = query.first()

    if machines_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "machine_type": machine_type,
            "manufacturer": manufacturer,
            "model_number": model_number,
            "created_at_dt": created_at_dt,
            "purchase_date": purchase_date,
            "updated_at_dt": updated_at_dt,
            "last_service_date": last_service_date,
            "running_hours_total": running_hours_total,
            "next_service_due_hours": next_service_due_hours,
        }.items():
            setattr(machines_edited_record, key, value)

        db.commit()

        db.refresh(machines_edited_record)

        machines_edited_record = (
            machines_edited_record.to_dict()
            if hasattr(machines_edited_record, "to_dict")
            else vars(machines_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"machines_edited_record": machines_edited_record},
    }
    return res


async def delete_machines_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Machines)
    query = query.filter(and_(models.Machines.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        machines_deleted = record_to_delete.to_dict()
    else:
        machines_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"machines_deleted": machines_deleted},
    }
    return res


async def get_suppliers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    suppliers_one = query.first()

    suppliers_one = (
        (
            suppliers_one.to_dict()
            if hasattr(suppliers_one, "to_dict")
            else vars(suppliers_one)
        )
        if suppliers_one
        else suppliers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_one": suppliers_one},
    }
    return res


async def post_suppliers(
    request: Request,
    db: Session,
    raw_data: schemas.PostSuppliers,
):
    name: str = raw_data.name
    contact: str = raw_data.contact
    village: str = raw_data.village
    district: str = raw_data.district
    bank_account_number: str = raw_data.bank_account_number
    bank_ifsc: str = raw_data.bank_ifsc
    bank_name: str = raw_data.bank_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "contact": contact,
        "village": village,
        "district": district,
        "bank_ifsc": bank_ifsc,
        "bank_name": bank_name,
        "created_at_dt": created_at_dt,
        "bank_account_number": bank_account_number,
    }
    new_suppliers = models.Suppliers(**record_to_be_added)
    db.add(new_suppliers)
    db.commit()
    db.refresh(new_suppliers)
    suppliers_inserted_record = new_suppliers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_inserted_record": suppliers_inserted_record},
    }
    return res


async def put_suppliers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSuppliersId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    contact: str = raw_data.contact
    village: str = raw_data.village
    district: str = raw_data.district
    bank_account_number: str = raw_data.bank_account_number
    bank_ifsc: str = raw_data.bank_ifsc
    bank_name: str = raw_data.bank_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))
    suppliers_edited_record = query.first()

    if suppliers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "contact": contact,
            "village": village,
            "district": district,
            "bank_ifsc": bank_ifsc,
            "bank_name": bank_name,
            "created_at_dt": created_at_dt,
            "bank_account_number": bank_account_number,
        }.items():
            setattr(suppliers_edited_record, key, value)

        db.commit()

        db.refresh(suppliers_edited_record)

        suppliers_edited_record = (
            suppliers_edited_record.to_dict()
            if hasattr(suppliers_edited_record, "to_dict")
            else vars(suppliers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_edited_record": suppliers_edited_record},
    }
    return res


async def delete_suppliers_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Suppliers)
    query = query.filter(and_(models.Suppliers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        suppliers_deleted = record_to_delete.to_dict()
    else:
        suppliers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"suppliers_deleted": suppliers_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_sales_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SalesOrderItems)
    query = query.filter(and_(models.SalesOrderItems.id == id))

    sales_order_items_one = query.first()

    sales_order_items_one = (
        (
            sales_order_items_one.to_dict()
            if hasattr(sales_order_items_one, "to_dict")
            else vars(sales_order_items_one)
        )
        if sales_order_items_one
        else sales_order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_order_items_one": sales_order_items_one},
    }
    return res


async def post_sales_order_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostSalesOrderItems,
):
    sales_order_id: Union[int, float] = raw_data.sales_order_id
    inventory_item_id: Union[int, float] = raw_data.inventory_item_id
    quantity_kg: float = raw_data.quantity_kg
    price_per_kg: float = raw_data.price_per_kg
    line_total: float = raw_data.line_total

    record_to_be_added = {
        "line_total": line_total,
        "quantity_kg": quantity_kg,
        "price_per_kg": price_per_kg,
        "sales_order_id": sales_order_id,
        "inventory_item_id": inventory_item_id,
    }
    new_sales_order_items = models.SalesOrderItems(**record_to_be_added)
    db.add(new_sales_order_items)
    db.commit()
    db.refresh(new_sales_order_items)
    sales_order_items_inserted_record = new_sales_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "sales_order_items_inserted_record": sales_order_items_inserted_record
        },
    }
    return res


async def put_sales_order_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSalesOrderItemsId,
):
    id: str = raw_data.id
    sales_order_id: Union[int, float] = raw_data.sales_order_id
    inventory_item_id: Union[int, float] = raw_data.inventory_item_id
    quantity_kg: float = raw_data.quantity_kg
    price_per_kg: float = raw_data.price_per_kg
    line_total: float = raw_data.line_total

    query = db.query(models.SalesOrderItems)
    query = query.filter(and_(models.SalesOrderItems.id == id))
    sales_order_items_edited_record = query.first()

    if sales_order_items_edited_record:
        for key, value in {
            "id": id,
            "line_total": line_total,
            "quantity_kg": quantity_kg,
            "price_per_kg": price_per_kg,
            "sales_order_id": sales_order_id,
            "inventory_item_id": inventory_item_id,
        }.items():
            setattr(sales_order_items_edited_record, key, value)

        db.commit()

        db.refresh(sales_order_items_edited_record)

        sales_order_items_edited_record = (
            sales_order_items_edited_record.to_dict()
            if hasattr(sales_order_items_edited_record, "to_dict")
            else vars(sales_order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_order_items_edited_record": sales_order_items_edited_record},
    }
    return res


async def delete_sales_order_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SalesOrderItems)
    query = query.filter(and_(models.SalesOrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sales_order_items_deleted = record_to_delete.to_dict()
    else:
        sales_order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sales_order_items_deleted": sales_order_items_deleted},
    }
    return res


async def get_milling_costs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MillingCosts)
    query = query.filter(and_(models.MillingCosts.id == id))

    milling_costs_one = query.first()

    milling_costs_one = (
        (
            milling_costs_one.to_dict()
            if hasattr(milling_costs_one, "to_dict")
            else vars(milling_costs_one)
        )
        if milling_costs_one
        else milling_costs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_costs_one": milling_costs_one},
    }
    return res


async def post_milling_costs(
    request: Request,
    db: Session,
    raw_data: schemas.PostMillingCosts,
):
    batch_id: Union[int, float] = raw_data.batch_id
    cost_type: str = raw_data.cost_type
    amount: float = raw_data.amount
    cost_date: str = convert_to_datetime(raw_data.cost_date)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "amount": amount,
        "batch_id": batch_id,
        "cost_date": cost_date,
        "cost_type": cost_type,
        "created_at_dt": created_at_dt,
    }
    new_milling_costs = models.MillingCosts(**record_to_be_added)
    db.add(new_milling_costs)
    db.commit()
    db.refresh(new_milling_costs)
    milling_costs_inserted_record = new_milling_costs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_costs_inserted_record": milling_costs_inserted_record},
    }
    return res


async def put_milling_costs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMillingCostsId,
):
    id: str = raw_data.id
    batch_id: Union[int, float] = raw_data.batch_id
    cost_type: str = raw_data.cost_type
    amount: float = raw_data.amount
    cost_date: str = convert_to_datetime(raw_data.cost_date)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MillingCosts)
    query = query.filter(and_(models.MillingCosts.id == id))
    milling_costs_edited_record = query.first()

    if milling_costs_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "amount": amount,
            "batch_id": batch_id,
            "cost_date": cost_date,
            "cost_type": cost_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(milling_costs_edited_record, key, value)

        db.commit()

        db.refresh(milling_costs_edited_record)

        milling_costs_edited_record = (
            milling_costs_edited_record.to_dict()
            if hasattr(milling_costs_edited_record, "to_dict")
            else vars(milling_costs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_costs_edited_record": milling_costs_edited_record},
    }
    return res


async def delete_milling_costs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MillingCosts)
    query = query.filter(and_(models.MillingCosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        milling_costs_deleted = record_to_delete.to_dict()
    else:
        milling_costs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milling_costs_deleted": milling_costs_deleted},
    }
    return res


async def get_procurement_costs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProcurementCosts)
    query = query.filter(and_(models.ProcurementCosts.id == id))

    procurement_costs_one = query.first()

    procurement_costs_one = (
        (
            procurement_costs_one.to_dict()
            if hasattr(procurement_costs_one, "to_dict")
            else vars(procurement_costs_one)
        )
        if procurement_costs_one
        else procurement_costs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"procurement_costs_one": procurement_costs_one},
    }
    return res


async def post_procurement_costs(
    request: Request,
    db: Session,
    raw_data: schemas.PostProcurementCosts,
):
    lot_id: Union[int, float] = raw_data.lot_id
    cost_type: str = raw_data.cost_type
    amount: float = raw_data.amount
    cost_date: str = convert_to_datetime(raw_data.cost_date)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "amount": amount,
        "lot_id": lot_id,
        "cost_date": cost_date,
        "cost_type": cost_type,
        "created_at_dt": created_at_dt,
    }
    new_procurement_costs = models.ProcurementCosts(**record_to_be_added)
    db.add(new_procurement_costs)
    db.commit()
    db.refresh(new_procurement_costs)
    procurement_costs_inserted_record = new_procurement_costs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "procurement_costs_inserted_record": procurement_costs_inserted_record
        },
    }
    return res


async def put_procurement_costs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProcurementCostsId,
):
    id: str = raw_data.id
    lot_id: Union[int, float] = raw_data.lot_id
    cost_type: str = raw_data.cost_type
    amount: float = raw_data.amount
    cost_date: str = convert_to_datetime(raw_data.cost_date)
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProcurementCosts)
    query = query.filter(and_(models.ProcurementCosts.id == id))
    procurement_costs_edited_record = query.first()

    if procurement_costs_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "amount": amount,
            "lot_id": lot_id,
            "cost_date": cost_date,
            "cost_type": cost_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(procurement_costs_edited_record, key, value)

        db.commit()

        db.refresh(procurement_costs_edited_record)

        procurement_costs_edited_record = (
            procurement_costs_edited_record.to_dict()
            if hasattr(procurement_costs_edited_record, "to_dict")
            else vars(procurement_costs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"procurement_costs_edited_record": procurement_costs_edited_record},
    }
    return res


async def delete_procurement_costs_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProcurementCosts)
    query = query.filter(and_(models.ProcurementCosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        procurement_costs_deleted = record_to_delete.to_dict()
    else:
        procurement_costs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"procurement_costs_deleted": procurement_costs_deleted},
    }
    return res


async def get_quality_thresholds_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.QualityThresholds)
    query = query.filter(and_(models.QualityThresholds.id == id))

    quality_thresholds_one = query.first()

    quality_thresholds_one = (
        (
            quality_thresholds_one.to_dict()
            if hasattr(quality_thresholds_one, "to_dict")
            else vars(quality_thresholds_one)
        )
        if quality_thresholds_one
        else quality_thresholds_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_thresholds_one": quality_thresholds_one},
    }
    return res


async def post_quality_thresholds(
    request: Request,
    db: Session,
    raw_data: schemas.PostQualityThresholds,
):
    grade_name: str = raw_data.grade_name
    max_moisture_pct: float = raw_data.max_moisture_pct
    max_broken_pct: float = raw_data.max_broken_pct
    max_chalky_pct: float = raw_data.max_chalky_pct
    max_foreign_matter_pct: float = raw_data.max_foreign_matter_pct
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "grade_name": grade_name,
        "updated_at_dt": updated_at_dt,
        "max_broken_pct": max_broken_pct,
        "max_chalky_pct": max_chalky_pct,
        "max_moisture_pct": max_moisture_pct,
        "max_foreign_matter_pct": max_foreign_matter_pct,
    }
    new_quality_thresholds = models.QualityThresholds(**record_to_be_added)
    db.add(new_quality_thresholds)
    db.commit()
    db.refresh(new_quality_thresholds)
    quality_thresholds_inserted_record = new_quality_thresholds.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "quality_thresholds_inserted_record": quality_thresholds_inserted_record
        },
    }
    return res


async def put_quality_thresholds_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutQualityThresholdsId,
):
    id: str = raw_data.id
    grade_name: str = raw_data.grade_name
    max_moisture_pct: float = raw_data.max_moisture_pct
    max_broken_pct: float = raw_data.max_broken_pct
    max_chalky_pct: float = raw_data.max_chalky_pct
    max_foreign_matter_pct: float = raw_data.max_foreign_matter_pct
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.QualityThresholds)
    query = query.filter(and_(models.QualityThresholds.id == id))
    quality_thresholds_edited_record = query.first()

    if quality_thresholds_edited_record:
        for key, value in {
            "id": id,
            "grade_name": grade_name,
            "updated_at_dt": updated_at_dt,
            "max_broken_pct": max_broken_pct,
            "max_chalky_pct": max_chalky_pct,
            "max_moisture_pct": max_moisture_pct,
            "max_foreign_matter_pct": max_foreign_matter_pct,
        }.items():
            setattr(quality_thresholds_edited_record, key, value)

        db.commit()

        db.refresh(quality_thresholds_edited_record)

        quality_thresholds_edited_record = (
            quality_thresholds_edited_record.to_dict()
            if hasattr(quality_thresholds_edited_record, "to_dict")
            else vars(quality_thresholds_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_thresholds_edited_record": quality_thresholds_edited_record},
    }
    return res


async def delete_quality_thresholds_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.QualityThresholds)
    query = query.filter(and_(models.QualityThresholds.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        quality_thresholds_deleted = record_to_delete.to_dict()
    else:
        quality_thresholds_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quality_thresholds_deleted": quality_thresholds_deleted},
    }
    return res


async def get_work_order_spare_parts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WorkOrderSpareParts)
    query = query.filter(and_(models.WorkOrderSpareParts.id == id))

    work_order_spare_parts_one = query.first()

    work_order_spare_parts_one = (
        (
            work_order_spare_parts_one.to_dict()
            if hasattr(work_order_spare_parts_one, "to_dict")
            else vars(work_order_spare_parts_one)
        )
        if work_order_spare_parts_one
        else work_order_spare_parts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_order_spare_parts_one": work_order_spare_parts_one},
    }
    return res


async def post_work_order_spare_parts(
    request: Request,
    db: Session,
    raw_data: schemas.PostWorkOrderSpareParts,
):
    work_order_id: Union[int, float] = raw_data.work_order_id
    spare_part_id: Union[int, float] = raw_data.spare_part_id
    quantity_used: Union[int, float] = raw_data.quantity_used

    record_to_be_added = {
        "quantity_used": quantity_used,
        "spare_part_id": spare_part_id,
        "work_order_id": work_order_id,
    }
    new_work_order_spare_parts = models.WorkOrderSpareParts(**record_to_be_added)
    db.add(new_work_order_spare_parts)
    db.commit()
    db.refresh(new_work_order_spare_parts)
    work_order_spare_parts_inserted_record = new_work_order_spare_parts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "work_order_spare_parts_inserted_record": work_order_spare_parts_inserted_record
        },
    }
    return res


async def put_work_order_spare_parts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWorkOrderSparePartsId,
):
    id: str = raw_data.id
    work_order_id: Union[int, float] = raw_data.work_order_id
    spare_part_id: Union[int, float] = raw_data.spare_part_id
    quantity_used: Union[int, float] = raw_data.quantity_used

    query = db.query(models.WorkOrderSpareParts)
    query = query.filter(and_(models.WorkOrderSpareParts.id == id))
    work_order_spare_parts_edited_record = query.first()

    if work_order_spare_parts_edited_record:
        for key, value in {
            "id": id,
            "quantity_used": quantity_used,
            "spare_part_id": spare_part_id,
            "work_order_id": work_order_id,
        }.items():
            setattr(work_order_spare_parts_edited_record, key, value)

        db.commit()

        db.refresh(work_order_spare_parts_edited_record)

        work_order_spare_parts_edited_record = (
            work_order_spare_parts_edited_record.to_dict()
            if hasattr(work_order_spare_parts_edited_record, "to_dict")
            else vars(work_order_spare_parts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "work_order_spare_parts_edited_record": work_order_spare_parts_edited_record
        },
    }
    return res


async def delete_work_order_spare_parts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WorkOrderSpareParts)
    query = query.filter(and_(models.WorkOrderSpareParts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        work_order_spare_parts_deleted = record_to_delete.to_dict()
    else:
        work_order_spare_parts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"work_order_spare_parts_deleted": work_order_spare_parts_deleted},
    }
    return res
