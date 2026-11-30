"""Reproducible real-data checks and provenance for the Teammate 2 handoff.

"""
# Course: CS 513; First Name: Sneh; Last Name: Nada; ID: 20047008.
import hashlib
import json
import platform
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import sklearn

import config
from src import common, prep


def main():
    config.RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    df = prep.load_table()
    train, test = prep.split_by_building(df)
    assert len(df) > 0 and set(df.is_unsafe.unique()) == {0, 1}
    assert not df.duplicated(['bin', 'cycle']).any()
    assert not set(train.bin) & set(test.bin)
    assert df.is_unsafe.eq(df.rating.eq('UNSAFE').astype(int)).all()
    assert df.bin.str.fullmatch(r'\d+').all()
    assert df.bbl.dropna().str.fullmatch(r'\d{10}').all()
    assert df.p_age_at_filing.dropna().ge(0).all()
    assert df.p_years_since_alter.dropna().gt(0).all()
    assert df.v_years_since_last.dropna().gt(0).all()
    history = ['v_total', 'v_class1', 'v_construction', 'v_last5yrs', 'v_any']
    assert df.loc[df.filing_date.isna(), history].isna().all().all()
    assert df.v_class1.le(df.v_total).fillna(False).sum() == df.v_total.notna().sum()
    assert df.v_last5yrs.le(df.v_total).fillna(False).sum() == df.v_total.notna().sum()
    fold_rows = []
    for fold, (a, b) in enumerate(prep.cv_folds().split(train, train.is_unsafe, train.bin), 1):
        tr, va = train.iloc[a], train.iloc[b]
        assert not set(tr.bin) & set(va.bin)
        assert tr.is_unsafe.nunique() == va.is_unsafe.nunique() == 2
        fold_rows.append({'fold': fold, 'train_rows': len(tr), 'validation_rows': len(va),
                          'validation_unsafe': int(va.is_unsafe.sum()), 'building_overlap': 0})
    pd.DataFrame(fold_rows).to_csv(config.RESULTS_DIR / 'cv_fold_audit.csv', index=False)
    split = pd.concat([train[['bin']].assign(split='train'), test[['bin']].assign(split='test')])
    split.drop_duplicates().sort_values('bin').to_csv(config.RESULTS_DIR / 'building_split.csv', index=False)
    df.isna().agg(['sum', 'mean']).T.rename(columns={'sum':'missing_count','mean':'missing_share'}).to_csv(
        config.RESULTS_DIR / 'missing_values.csv')
    manifest = []
    for name, spec in config.DATASETS.items():
        path = config.RAW_DIR / f'{name}.csv'
        raw = common.read_raw(name)
        manifest.append({'dataset': name, 'id': spec['id'], 'url': f"https://data.cityofnewyork.us/d/{spec['id']}",
                         'rows': len(raw), 'columns': list(raw.columns), 'bytes': path.stat().st_size,
                         'file_modified_utc': datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(),
                         'sha256': hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()})
    summary = {
        'download_date_user_timezone': '2026-11-29',
        'audit_time_utc': datetime.now(timezone.utc).isoformat(),
        'python': platform.python_version(), 'pandas': pd.__version__, 'numpy': np.__version__,
        'scikit_learn': sklearn.__version__, 'seed': config.SEED, 'sampling': 'none; all eligible filings',
        'rows': len(df), 'buildings': df.bin.nunique(), 'ratings': df.rating.value_counts().to_dict(),
        'unsafe_share': df.is_unsafe.mean(), 'missing_filing_dates': int(df.filing_date.isna().sum()),
        'date_min': str(df.filing_date.min()), 'date_max': str(df.filing_date.max()),
        'pluto_matched_share': df.pluto_matched.mean(),
        'train_rows': len(train), 'test_rows': len(test),
        'train_buildings': train.bin.nunique(), 'test_buildings': test.bin.nunique(),
        'train_unsafe': int(train.is_unsafe.sum()), 'test_unsafe': int(test.is_unsafe.sum()),
        'building_overlap': 0, 'folds': fold_rows, 'datasets': manifest,
        'feature_counts': {step: len(prep.feature_columns(df, step)) for step in prep.FEATURE_STEPS},
        'checks': 'PASS: labels, unique building/cycle, identifiers, split/fold isolation, nonnegative ages, strictly prior history, missing-date history'
    }
    (config.RESULTS_DIR / 'data_audit.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in summary.items() if k not in ['datasets','folds']}, indent=2))


if __name__ == '__main__':
    main()
