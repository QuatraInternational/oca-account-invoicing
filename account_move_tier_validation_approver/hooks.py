# Copyright 2021 ForgeFlow, S.L.
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging

from odoo.tools.sql import column_exists, create_column

_logger = logging.getLogger(__name__)


def pre_init_hook(env):
    """Create account_move.approver_id ahead of the ORM."""
    if not column_exists(env.cr, "account_move", "approver_id"):
        _logger.info("Create account_move column approver_id")
        create_column(env.cr, "account_move", "approver_id", "int4")
