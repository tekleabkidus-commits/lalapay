# Correction to REQ017 field-contract prose

The paragraph beginning "Reason engine domains11" in frozen REQ017's `delivery/ui/U00/preparation-017/FIELD-CONTRACT.md` incorrectly names `NAME_MISMATCH` and `WRONG_PAYMENT_METHOD` as protected destination reason codes. Those names are not aliases or accepted catalog values.

The exact protected destination CANCEL codes in source2.1.0 domains11 section7 are `ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT`, `INVALID_ACCOUNT_NUMBER` and `ACCOUNT_NOT_FOUND`.

REQ017's actual `frontend/apps/agent-portal/src/withdrawal-fixtures.ts` already uses these three correct codes in `protectedCancel`; its SOURCE-READS also includes the exact source rows. This correction changes no executable input, protected action, fixture or test result. The other five protected reasons and their non-agent restrictions remain as documented. SOURCE-IDENTITY-ERRATUM.json pins the frozen prose, implementation and normative rows.

Read REQ017 FIELD-CONTRACT with this correction. REQ017 bytes remain unchanged. A identified this during018 source-context review and notified B while its017 review was running; B's independent disposition remains separate.
