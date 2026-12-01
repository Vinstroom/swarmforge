"""Helper module for serializing and deserializing message bus payloads."""

from __future__ import annotations

import json
from dataclasses import asdict, is_dataclass
from typing import Any, Dict, Type, TypeVar, Union

T = TypeVar('T')

def serialize_message(
    message: Union[Dict[str, Any], Any],
    *,
    ensure_ascii: bool = False,
    indent: int | None = None,
) -> str:
    """
    Serialize a message payload to a JSON string.

    Args:
        message: The message payload to serialize. Can be a dict or a dataclass.
        ensure_ascii: If True, escape non-ASCII characters.
        indent: If provided, pretty-print the JSON with this indentation.

    Returns:
        JSON string representation of the message.

    Raises:
        TypeError: If the message cannot be serialized to JSON.
    """
    if isinstance(message, dict):
        return json.dumps(message, ensure_ascii=ensure_ascii, indent=indent)
    elif is_dataclass(message):
        return json.dumps(asdict(message), ensure_ascii=ensure_ascii, indent=indent)
    else:
        raise TypeError(f"Unsupported message type: {type(message)}")

def deserialize_message(
    data: str,
    message_type: Type[T],
    *,
    ensure_ascii: bool = False,
) -> T:
    """
    Deserialize a JSON string into a message payload.

    Args:
        data: JSON string to deserialize.
        message_type: The target type (e.g., Dict[str, Any] or a dataclass).
        ensure_ascii: If True, decode escaped non-ASCII characters.

    Returns:
        Deserialized message payload.

    Raises:
        json.JSONDecodeError: If the JSON string is invalid.
        TypeError: If deserialization fails.
    """
    parsed = json.loads(data, ensure_ascii=ensure_ascii)

    if message_type is dict:
        return parsed
    elif is_dataclass(message_type):
        return message_type(**parsed)
    else:
        raise TypeError(f"Unsupported message type: {message_type}")

def serialize_message_batch(
    messages: list[Union[Dict[str, Any], Any]],
    *,
    ensure_ascii: bool = False,
    indent: int | None = None,
) -> str:
    """
    Serialize a batch of messages to a JSON string.

    Args:
        messages: List of message payloads to serialize.
        ensure_ascii: If True, escape non-ASCII characters.
        indent: If provided, pretty-print the JSON with this indentation.

    Returns:
        JSON string representation of the message batch.

    Raises:
        TypeError: If any message cannot be serialized to JSON.
    """
    serialized = [serialize_message(msg, ensure_ascii=ensure_ascii) for msg in messages]
    return json.dumps(serialized, ensure_ascii=ensure_ascii, indent=indent)

def deserialize_message_batch(
    data: str,
    message_type: Type[T],
    *,
    ensure_ascii: bool = False,
) -> list[T]:
    """
    Deserialize a JSON string into a batch of message payloads.

    Args:
        data: JSON string containing a batch of messages.
        message_type: The target type (e.g., Dict[str, Any] or a dataclass).
        ensure_ascii: If True, decode escaped non-ASCII characters.

    Returns:
        List of deserialized message payloads.

    Raises:
        json.JSONDecodeError: If the JSON string is invalid.
        TypeError: If deserialization fails.
    """
    parsed = json.loads(data, ensure_ascii=ensure_ascii)
    return [deserialize_message(msg, message_type, ensure_ascii=ensure_ascii) for msg in parsed]
