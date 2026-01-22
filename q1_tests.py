from q1_dict_str_int_decorator import DictStrIntTypeError, require_dict_str_int


@require_dict_str_int()
def uses_payload(payload: dict[str, int]) -> int:
    return sum(payload.values())


@require_dict_str_int(arg_name="metrics")
def uses_named_arg(user_id: str, metrics: dict[str, int]) -> tuple[str, int]:
    return user_id, sum(metrics.values())


def run() -> None:
    # Pass cases
    assert uses_payload({"a": 1, "b": 2}) == 3
    assert uses_named_arg("u1", metrics={"x": 10}) == ("u1", 10)
    assert uses_named_arg("u2", {"y": 5}) == ("u2", 5)

    # Fail cases
    for bad in [
        {"a": 1.0},          # non-int value
        {1: 2},              # non-str key
        {"a": True},         # bool rejected
        [("a", 1)],          # not a dict
        {"a": 1, "b": "2"},  # mixed value types
    ]:
        try:
            uses_payload(bad)  # type: ignore[arg-type]
            raise AssertionError("Expected DictStrIntTypeError")
        except DictStrIntTypeError:
            pass

    try:
        uses_named_arg("u3", payload={"a": 1})  # type: ignore[call-arg]
        raise AssertionError("Expected TypeError")
    except TypeError:
        # Python itself rejects unknown kwargs here, which is fine.
        pass

    print("All tests passed.")


if __name__ == "__main__":
    run()
