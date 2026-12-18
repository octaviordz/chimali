package com.chimali.security;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.database.Cursor;
import android.database.MatrixCursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;

import java.io.BufferedReader;
import java.io.FileNotFoundException;
import java.io.InputStreamReader;
import java.util.regex.Pattern;

/** Read-only shell bridge for sanitized clipboard observer receipts in instrumentation tests. */
public final class ClipboardObserverResultProvider extends ContentProvider {
    private static final Pattern RECEIPT_NAME = Pattern.compile(
            "clipboard-observer-result-[A-Za-z0-9_-]{1,96}\\.json");

    @Override
    public boolean onCreate() {
        return true;
    }

    @Override
    public Cursor query(Uri uri, String[] projection, String selection, String[] selectionArgs,
                        String sortOrder) {
        String fileName = uri.getLastPathSegment();
        if (fileName == null || !RECEIPT_NAME.matcher(fileName).matches()) return null;
        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(contextOrThrow().openFileInput(fileName)))) {
            StringBuilder json = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) json.append(line);
            MatrixCursor result = new MatrixCursor(new String[] {"json"}, 1);
            result.addRow(new Object[] {json.toString()});
            return result;
        } catch (FileNotFoundException missing) {
            return new MatrixCursor(new String[] {"json"});
        } catch (Exception failure) {
            return new MatrixCursor(new String[] {"json"});
        }
    }

    @Override
    public String getType(Uri uri) {
        return "application/json";
    }

    @Override
    public Uri insert(Uri uri, ContentValues values) {
        throw new UnsupportedOperationException("Read-only provider");
    }

    @Override
    public int delete(Uri uri, String selection, String[] selectionArgs) {
        throw new UnsupportedOperationException("Read-only provider");
    }

    @Override
    public int update(Uri uri, ContentValues values, String selection, String[] selectionArgs) {
        throw new UnsupportedOperationException("Read-only provider");
    }

    @Override
    public ParcelFileDescriptor openFile(Uri uri, String mode) throws FileNotFoundException {
        throw new FileNotFoundException("File access is disabled; use sanitized receipt query");
    }

    private android.content.Context contextOrThrow() {
        android.content.Context context = getContext();
        if (context == null) throw new IllegalStateException("Provider is not attached");
        return context;
    }
}
