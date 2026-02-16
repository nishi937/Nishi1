def validate(central_df, fenergo_df, gcars_df):

    errors = []
    duplicate_issues = {}
    referential_integrity = True

    # Duplicate check
    if central_df.duplicated(subset=["kyc_unified_id", "snapshot_date"]).any():
        duplicate_issues["central_identity"] = "Duplicate unified IDs found"
        errors.append("Duplicate unified IDs in central identity")

    # Referential integrity check
    missing_fk = gcars_df[
        ~gcars_df["kyc_unified_id"].isin(central_df["kyc_unified_id"])
    ]

    if not missing_fk.empty:
        referential_integrity = False
        errors.append("GCARS contains kyc_unified_id not present in CENTRAL_IDENTITY")

    results = {
        "snapshot_date": central_df["snapshot_date"].iloc[0].strftime("%Y-%m-%d"),
        "row_counts": {
            "central_identity": len(central_df),
            "fenergo_data": len(fenergo_df),
            "gcars_data": len(gcars_df)
        },
        "duplicate_issues": duplicate_issues,
        "referential_integrity": referential_integrity,
        "errors": errors,
        "is_valid": len(errors) == 0
    }

    return results
