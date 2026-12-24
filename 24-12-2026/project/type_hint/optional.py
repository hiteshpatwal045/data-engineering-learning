from typing import Optional


def find_user(user_id : int) -> Optional[str | None]:
  if user_id == 1:
    return "Hitesh"

  return None

print(find_user(1))
print(find_user(2))
