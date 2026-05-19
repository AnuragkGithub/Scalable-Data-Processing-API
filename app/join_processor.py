import csv
import pandas as pd
from app.logger_config import logger
from app.config import (
    USERS_FILE,
    TRANSACTIONS_FILE,
    OUTPUT_FILE,
    USER_CHUNK_SIZE,
    TRANSACTION_CHUNK_SIZE
)


class JoinProcessor:

    def __init__(self):
        self.user_lookup = {}

    def load_users(self):
        logger.info("Loading users into memory-efficient lookup")

        for chunk in pd.read_csv(
            USERS_FILE,
            chunksize=USER_CHUNK_SIZE,
            usecols=["user_id", "name", "signup_date"]
        ):

            for row in chunk.itertuples(index=False):

                self.user_lookup[row.user_id] = (
                    row.name,
                    row.signup_date
                )

        logger.info(
            f"Loaded {len(self.user_lookup)} users successfully"
        )

    def process_transactions(self):

        logger.info("Processing transactions started")

        with open(
            OUTPUT_FILE,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as outfile:

            writer = csv.writer(outfile)

            writer.writerow([
                "transaction_id",
                "user_id",
                "name",
                "signup_date",
                "amount"
            ])

            for chunk in pd.read_csv(
                TRANSACTIONS_FILE,
                chunksize=TRANSACTION_CHUNK_SIZE,
                usecols=[
                    "transaction_id",
                    "user_id",
                    "amount"
                ]
            ):

                output_rows = []

                for row in chunk.itertuples(index=False):

                    user_data = self.user_lookup.get(
                        row.user_id
                    )

                    if user_data:

                        output_rows.append([
                            row.transaction_id,
                            row.user_id,
                            user_data[0],
                            user_data[1],
                            row.amount
                        ])

                writer.writerows(output_rows)

        logger.info("Transactions processing completed")

    def execute_join(self):

        logger.info("JOIN OPERATION STARTED")

        self.load_users()

        self.process_transactions()

        logger.info("JOIN OPERATION COMPLETED")


def perform_join():
    processor = JoinProcessor()
    processor.execute_join()
