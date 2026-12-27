

from langchain.tools import tool


@tool
def check_vpn_status(employee_id: str) -> str:
    """
    Check the VPN status of an employee.

    Args:
        employee_id (str): The unique identifier of the employee.

    Returns:
        str: The VPN status of the employee.
    """
    # Placeholder for actual VPN status checking logic
    # In a real implementation, this would query a database or an API
    vpn_data = {
        "EMP101": {
            "service_status": "healthy",
            "connection_status": "failed"
        },
        "EMP102": {
            "service_status": "healthy",
            "connection_status": "connected"
        }
    }

    return vpn_data.get(
        employee_id,
        {"error": "Employee not found"}
    )

@tool
def get_device_information(employee_id: str) -> dict:
    """Retrieve operating system and VPN configuration
    information for an employee's device."""

    devices = {
        "EMP101": {
            "operating_system": "Windows 11",
            "recent_update": True,
            "vpn_configuration": "outdated"
        },
        "EMP102": {
            "operating_system": "Windows 11",
            "recent_update": False,
            "vpn_configuration": "current"
        }
    }

    return devices.get(
        employee_id,
        {"error": "Device not found"}
    )


@tool
def get_user_status(employee_id: str) -> dict:
    """Check whether an employee account is active,
    locked or disabled."""

    users = {
        "EMP101": {
            "account_status": "active",
            "account_locked": False
        },
        "EMP102": {
            "account_status": "locked",
            "account_locked": True
        }
    }

    return users.get(
        employee_id,
        {"error": "Employee not found"}
    )