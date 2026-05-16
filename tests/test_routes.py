######################################################################
# Copyright 2016, 2023 John J. Rofrano. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
######################################################################

"""
Product API Routes
"""

from flask import request, abort
from service import app
from service.common import status
from service.models import Product, Category


######################################################################
# READ A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["GET"])
def get_products(product_id):
    """
    Retrieve a single Product
    """

    app.logger.info(
        "Request to Retrieve a product with id [%s]",
        product_id
    )

    product = Product.find(product_id)

    if not product:
        abort(
            status.HTTP_404_NOT_FOUND,
            f"Product with id '{product_id}' was not found."
        )

    app.logger.info(
        "Returning product: %s",
        product.name
    )

    return product.serialize(), status.HTTP_200_OK


######################################################################
# UPDATE A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_products(product_id):
    """
    Update an existing Product
    """

    app.logger.info(
        "Request to Update a product with id [%s]",
        product_id
    )

    product = Product.find(product_id)

    if not product:
        abort(
            status.HTTP_404_NOT_FOUND,
            f"Product with id '{product_id}' was not found."
        )

    product.deserialize(request.get_json())
    product.id = product_id
    product.update()

    app.logger.info(
        "Product with ID [%s] updated.",
        product_id
    )

    return product.serialize(), status.HTTP_200_OK


######################################################################
# DELETE A PRODUCT
######################################################################
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_products(product_id):
    """
    Delete a Product
    """

    app.logger.info(
        "Request to Delete product with id [%s]",
        product_id
    )

    product = Product.find(product_id)

    if product:
        product.delete()

    app.logger.info(
        "Product with ID [%s] delete complete.",
        product_id
    )

    return "", status.HTTP_204_NO_CONTENT


######################################################################
# LIST ALL PRODUCTS
######################################################################
@app.route("/products", methods=["GET"])
def list_products():
    """
    Returns all Products
    """

    app.logger.info("Request to list Products...")

    products = []

    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    if name:
        app.logger.info(
            "Find by name: %s",
            name
        )

        products = Product.find_by_name(name)

    elif category:
        app.logger.info(
            "Find by category: %s",
            category
        )

        category_value = getattr(
            Category,
            category.upper()
        )

        products = Product.find_by_category(
            category_value
        )

    elif available:
        app.logger.info(
            "Find by availability: %s",
            available
        )

        available_value = available.lower() in [
            "true",
            "1",
            "yes"
        ]

        products = Product.find_by_availability(
            available_value
        )

    else:
        app.logger.info("Find all")

        products = Product.all()

    results = [
        product.serialize()
        for product in products
    ]

    app.logger.info(
        "[%s] Products returned",
        len(results)
    )

    return results, status.HTTP_200_OK