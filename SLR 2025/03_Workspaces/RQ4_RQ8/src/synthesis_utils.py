from __future__ import annotations
import pandas as pd

def short_reference(authors, year):
    """Return the short supporting-reference label used in synthesis tables."""
    authors = "" if pd.isna(authors) else str(authors).strip()
    if pd.isna(year):
        return authors
    try:
        year = int(float(year))
    except Exception:
        year = str(year)
    return f"{authors} ({year})"

def make_reference_map(study_df, id_col="Study ID",
                       authors_col="Authors", year_col="Publication year"):
    return {
        row[id_col]: short_reference(row[authors_col], row[year_col])
        for _, row in study_df[[id_col, authors_col, year_col]].drop_duplicates(id_col).iterrows()
    }

def build_evidence_synthesis(membership_df, group_cols, reference_map,
                             id_col="Study ID", include_study_ids=False):
    """
    Group study-level memberships according to the analytical dimensions in group_cols.
    Each Study ID counts once per unique analytical combination.
    """
    data = membership_df[[id_col] + list(group_cols)].drop_duplicates()

    def refs(ids):
        ordered = sorted(set(ids))
        return "; ".join(reference_map[i] for i in ordered if i in reference_map)

    agg = {
        "n": (id_col, "nunique"),
        "Supporting references": (id_col, refs),
    }
    if include_study_ids:
        agg["Study IDs"] = (id_col, lambda x: ", ".join(map(str, sorted(set(x)))))

    out = (
        data.groupby(list(group_cols), dropna=False)
            .agg(**agg)
            .reset_index()
    )
    sort_cols = [group_cols[0], "n"] + list(group_cols[1:])
    ascending = [True, False] + [True] * (len(group_cols)-1)
    return out.sort_values(sort_cols, ascending=ascending).reset_index(drop=True)
