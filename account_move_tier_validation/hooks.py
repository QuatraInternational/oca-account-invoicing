# Copyright <2020> PESOL <info@pesol.es>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl)

import logging

from odoo.tools.sql import column_exists

_logger = logging.getLogger(__name__)


def pre_init_hook(env):
    """Create account_move.validation_status ahead of the ORM."""
    if not column_exists(env.cr, "account_move", "validation_status"):
        _logger.info("Create account_move column validation_status")
    env.cr.execute(
            "ALTER TABLE account_move "
            "ADD COLUMN validation_status varchar DEFAULT 'no'"
        )
