import logging

logger = logging.getLogger(__name__)

class ProcessingError(Exception):
  pass

def process_data(records):
  try:
    if "amount" not in records:
      raise ValueError("Missing Value")

    amount = float(records["amount"])
    if(amount < 0):
      raise ValueError("Can't be Negative Value")

    return amount * 1.1

  except (ValueError,TypeError) as err:
    raise ProcessingError("Unable to process the records") from err
  except Exception as err:
    print(f"Unexpected Error due to: {err}")
    raise

def main():
  try:
    result = process_data({"amount":"100"})
    print(f"Processed result: {result}")
  except ProcessingError as err:
    logger.error("%s: %s", err, err.__cause__)
  except Exception as err:
    print(err)

if __name__ == "__main__":
  main()