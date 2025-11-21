from django.db import transaction, IntegrityError

def bulk_insert(model_class, data_list, batch_size=1000):
    """
    Efficiently inserts a list of dictionaries into the database with detailed debug logs.
    """

    print(f"\n===== BULK INSERT START: {model_class.__name__} =====")
    print(f"Total rows received: {len(data_list)}")

    if not data_list:
        print("No data provided — exiting.")
        return

    # Print first 3 rows to inspect structure
    print("\nSample rows (first 3):")
    for sample in data_list[:3]:
        print(sample)

    total = len(data_list)
    batch_num = 0

    for start in range(0, total, batch_size):
        batch_num += 1
        end = start + batch_size
        batch = data_list[start:end]

        print(f"\n--- Batch {batch_num} | Rows {start} to {end-1} ---")
        print(f"Batch size: {len(batch)}")

        # Debug: Print keys for model mapping
        print("Model fields:", [f.name for f in model_class._meta.fields])
        print("Incoming row keys:", list(batch[0].keys()))

        # Convert dicts → model objects
        objs = []
        for i, row in enumerate(batch):
            try:
                obj = model_class(**row)
                objs.append(obj)
            except Exception as e:
                print(f"\n❌ ERROR constructing model object at row {start + i}:")
                print(f"Row data: {row}")
                print(f"Error: {e}")

        print(f"Objects constructed successfully: {len(objs)}")

        try:
            with transaction.atomic():
                model_class.objects.bulk_create(
                    objs,
                    batch_size=batch_size
                )
            print(f"✔ Batch {batch_num} inserted successfully.")
        except IntegrityError as e:
            print(f"\n❌ IntegrityError in batch {batch_num}: {e}")
        except Exception as e:
            print(f"\n❌ Unexpected error in batch {batch_num}: {e}")

    print(f"\n===== BULK INSERT COMPLETE: {model_class.__name__} =====\n")
