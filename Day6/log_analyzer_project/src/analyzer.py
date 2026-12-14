
"""
analyzer.py (Participant 2)

Performs Counter-based log aggregation, top recurring error identification,
last 7 days error monitoring, report duration calculation, and exports
operational summaries to console, text report, and CSV report.
"""

import csv
import logging

from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger("LogAnalyzerApp")


class LogAnalyzer:
    """Aggregates parsed log entries and generates operational reports."""

    def __init__(self, top_n: int = 5) -> None:

        self.top_n = max(1, top_n)

        # Overall statistics
        self.level_counts: Counter = Counter()
        self.module_counts: Counter = Counter()
        self.category_counts: Counter = Counter()

        # Overall recurring errors
        self.error_frequency: Counter = Counter()

        # Recurring warnings
        self.warning_frequency: Counter = Counter()

        # Errors occurring in the last 7 days
        self.recent_error_frequency: Counter = Counter()

        # Earliest and latest timestamps
        self.first_timestamp: str = "N/A"
        self.last_timestamp: str = "N/A"

        self.first_datetime: Optional[datetime] = None
        self.last_datetime: Optional[datetime] = None

        # File processing statistics
        self.stream_stats: Dict[str, int] = {
            "total_lines": 0,
            "parsed_lines": 0,
            "malformed_lines": 0,
        }

    # ---------------------------------------------------------
    # 1. PROCESS LOG ENTRIES
    # ---------------------------------------------------------

    def process_stream(self, parsed_entries) -> None:
        """Processes parsed log entries and calculates statistics."""

        logger.info("Starting log stream aggregation...")

        # Calculate the cutoff date for the last 7 days
        cutoff_date = datetime.now() - timedelta(days=7)

        for entry in parsed_entries:

            ts = entry["timestamp"]

            level = entry["level"]
            module = entry["module"]
            category = entry["category"]
            norm_msg = entry["normalized_message"]

            # Convert log timestamp into datetime
            try:
                log_time = datetime.fromisoformat(
                    ts.replace(",", ".")
                )

                # Convert timezone-aware timestamp to local time
                # so comparisons use the computer's local time.
                if log_time.tzinfo is not None:
                    log_time = log_time.astimezone().replace(
                        tzinfo=None
                    )

            except (ValueError, TypeError, AttributeError):
                logger.warning("Invalid timestamp: %s", ts)
                continue

            # Track the earliest timestamp
            if (
                self.first_datetime is None
                or log_time < self.first_datetime
            ):
                self.first_datetime = log_time
                self.first_timestamp = ts

            # Track the latest timestamp
            if (
                self.last_datetime is None
                or log_time > self.last_datetime
            ):
                self.last_datetime = log_time
                self.last_timestamp = ts

            # Update overall statistics
            self.level_counts[level] += 1
            self.module_counts[module] += 1
            self.category_counts[category] += 1

            # Process ERROR and CRITICAL entries
            if level in ("ERROR", "CRITICAL"):

                # Group similar errors across all dates
                error_key = (module, norm_msg)
                self.error_frequency[error_key] += 1

                # Count errors from the last 7 days
                if log_time >= cutoff_date:

                    recent_key = (
                        category,
                        module,
                        norm_msg
                    )

                    self.recent_error_frequency[recent_key] += 1

            # Process WARNING entries
            elif level == "WARNING":

                warning_key = (module, norm_msg)
                self.warning_frequency[warning_key] += 1

        logger.info("Log aggregation completed.")

    # ---------------------------------------------------------
    # 2. REPORT DURATION (DAYS)
    # ---------------------------------------------------------

    def get_report_duration_days(self) -> int:
        """
        Calculates the inclusive calendar-day duration
        between the earliest and latest log timestamps.
        """

        if (
            self.first_datetime is None
            or self.last_datetime is None
        ):
            return 0

        return (
            self.last_datetime.date() - self.first_datetime.date()
        ).days + 1

    # ---------------------------------------------------------
    # 3. GET TOP N RECURRING ERRORS (ALL TIME)
    # ---------------------------------------------------------

    def get_top_errors(self) -> List[Dict[str, Any]]:
        """Returns the top N most frequent recurring errors."""

        top_list = []

        for rank, ((module, message), count) in enumerate(
            self.error_frequency.most_common(self.top_n),
            start=1
        ):

            top_list.append({
                "rank": rank,
                "module": module,
                "error_pattern": message,
                "occurrences": count,
            })

        return top_list

    # ---------------------------------------------------------
    # 4. GET TOP ERRORS FROM LAST 7 DAYS
    # ---------------------------------------------------------

    def get_recent_top_errors(self) -> List[Dict[str, Any]]:
        """Returns the most frequent errors from the last 7 days."""

        recent_errors = []

        for rank, (
            (category, module, message), count
        ) in enumerate(
            self.recent_error_frequency.most_common(self.top_n),
            start=1
        ):

            recent_errors.append({
                "rank": rank,
                "category": category,
                "module": module,
                "error_pattern": message,
                "occurrences": count,
            })

        return recent_errors

    # ---------------------------------------------------------
    # 5. BUILD TEXT SUMMARY
    # ---------------------------------------------------------

    def build_text_summary(self, source_file: str) -> str:
        """Formats a clean, human-readable operational summary."""

        generated_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        total_errors = (
            self.level_counts["ERROR"]
            + self.level_counts["CRITICAL"]
        )

        total_warnings = self.level_counts["WARNING"]
        total_info = self.level_counts["INFO"]

        report_duration = self.get_report_duration_days()

        lines = [
            "=" * 72,
            "OPERATIONAL LOG ANALYSIS & ERROR MONITORING REPORT",
            "=" * 72,
            f"Source Log File   : {source_file}",
            f"Report Generated  : {generated_at}",
            f"Log Time Window   : {self.first_timestamp}  --> {self.last_timestamp}",
            f"Report Duration   : {report_duration} Days",
            "-" * 72,
            "1. FILE PROCESSING & SEVERITY OVERVIEW",
            "-" * 72,
            f"  Total Non-Empty Lines : {self.stream_stats['total_lines']}",
            f"  Successfully Parsed   : {self.stream_stats['parsed_lines']}",
            f"  Malformed / Skipped   : {self.stream_stats['malformed_lines']}",
            "",
            f"  INFO Entries          : {total_info}",
            f"  WARNING Entries       : {total_warnings}",
            f"  ERROR/CRITICAL        : {total_errors}",
            "-" * 72,
            "2. EVENT CLASSIFICATION BREAKDOWN",
            "-" * 72,
        ]

        # Event classification
        if self.category_counts:

            for category, count in self.category_counts.most_common():
                lines.append(
                    f"  {category:<30} : {count}"
                )

        else:
            lines.append("  No categorized events recorded.")

        # Overall recurring errors
        lines.extend([
            "-" * 72,
            f"3. TOP {self.top_n} RECURRING ERRORS (ALL TIME)",
            "-" * 72,
        ])

        top_errors = self.get_top_errors()

        if top_errors:

            for item in top_errors:

                lines.append(
                    f"  #{item['rank']} "
                    f"[{item['occurrences']}x] "
                    f"({item['module']}) -> "
                    f"{item['error_pattern']}"
                )

        else:
            lines.append("  No ERROR entries detected.")

        # Recent recurring errors
        lines.extend([
            "-" * 72,
            f"4. TOP {self.top_n} MOST FREQUENT ERRORS - LAST 7 DAYS",
            "-" * 72,
        ])

        recent_errors = self.get_recent_top_errors()

        if recent_errors:

            for item in recent_errors:

                lines.append(
                    f"  #{item['rank']} "
                    f"[{item['occurrences']}x] "
                    f"[{item['category']}] "
                    f"({item['module']}) -> "
                    f"{item['error_pattern']}"
                )

        else:
            lines.append(
                "  No ERROR/CRITICAL entries detected in the last 7 days."
            )

        # Active modules
        lines.extend([
            "-" * 72,
            "5. ACTIVE MODULES BY LOG VOLUME",
            "-" * 72,
        ])

        for module, count in self.module_counts.most_common():

            lines.append(
                f"  {module:<30} : {count}"
            )

        lines.append("=" * 72)

        return "\n".join(lines)

    # ---------------------------------------------------------
    # 6. EXPORT TEXT REPORT
    # ---------------------------------------------------------

    def export_text_report(
        self,
        source_file: str,
        output_path: str
    ) -> Path:
        """Writes the operational text summary to disk."""

        path = Path(output_path)

        # Create output directory if it does not exist
        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        report_content = self.build_text_summary(source_file)

        # Write report into TXT file
        path.write_text(
            report_content,
            encoding="utf-8"
        )

        logger.info("Text report saved to: %s", path)

        return path

    # ---------------------------------------------------------
    # 7. EXPORT CSV REPORT
    # ---------------------------------------------------------

    def export_csv_report(self, output_path: str) -> Path:
        """Exports structured analysis metrics and errors to CSV."""

        path = Path(output_path)

        # Create output directory if required
        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with path.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as csv_file:

            writer = csv.writer(csv_file)

            # CSV header
            writer.writerow([
                "Section",
                "Key / Module",
                "Detail / Error Pattern",
                "Count"
            ])

            # Report duration
            writer.writerow([
                "Report Duration",
                "Calendar Days",
                "Inclusive date range",
                self.get_report_duration_days()
            ])

            # Severity statistics
            for level, count in self.level_counts.most_common():

                writer.writerow([
                    "Severity Count",
                    level,
                    "Log severity total",
                    count
                ])

            # Category statistics
            for category, count in self.category_counts.most_common():

                writer.writerow([
                    "Event Category",
                    category,
                    "Classified event volume",
                    count
                ])

            # Overall recurring errors
            for item in self.get_top_errors():

                writer.writerow([
                    f"All-Time Top Error #{item['rank']}",
                    item["module"],
                    item["error_pattern"],
                    item["occurrences"]
                ])

            # Recent recurring errors
            for item in self.get_recent_top_errors():

                writer.writerow([
                    f"Last 7 Days Top Error #{item['rank']}",
                    item["module"],
                    item["error_pattern"],
                    item["occurrences"]
                ])

        logger.info("CSV report saved to: %s", path)

        return path
