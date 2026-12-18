package com.chimali.security;

import android.app.Activity;
import android.app.KeyguardManager;
import android.content.ClipData;
import android.content.ClipDescription;
import android.content.ClipboardManager;
import android.content.Context;
import android.os.Bundle;
import android.os.PersistableBundle;
import android.os.Process;
import android.os.SystemClock;
import android.content.Intent;
import android.view.Gravity;
import android.widget.TextView;

import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.util.regex.Pattern;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.atomic.AtomicBoolean;

/** Test-APK-only clipboard observer. It reads description metadata and never reads clip text. */
public final class ClipboardObserverActivity extends Activity {
    public static final String EXTRA_RUN_ID = "com.chimali.security.extra.RUN_ID";
    public static final String EXTRA_MODE = "com.chimali.security.extra.MODE";
    public static final String EXTRA_EXPECTED_TOKEN = "com.chimali.security.extra.EXPECTED_TOKEN";
    public static final String EXTRA_RESULT_TRANSPORT = "com.chimali.security.extra.RESULT_TRANSPORT";
    public static final String EXTRA_RESULT_PACKAGE = "com.chimali.security.extra.RESULT_PACKAGE";
    public static final String RESULT_TRANSPORT_BROADCAST = "broadcast";
    public static final String ACTION_OBSERVER_RESULT = "com.chimali.security.action.OBSERVER_RESULT";
    public static final String EXTRA_RESULT_JSON = "com.chimali.security.extra.RESULT_JSON";
    public static final String MODE_OBSERVE = "observe";
    public static final String MODE_CONTROL_MATCH = "control-match";
    public static final String MODE_CONTROL_MISMATCH = "control-mismatch";
    public static final String MODE_CONTROL_MISSING_SENSITIVE = "control-missing-sensitive";
    public static final String MODE_CONTROL_FALSE_SENSITIVE = "control-false-sensitive";
    public static final String MODE_CLEAR_IF_OWNED = "clear-if-owned";
    private static final String TOKEN_KEY = "com.chimali.clipboard.OWNERSHIP_TOKEN";
    private static final String EXPECTED_TOKEN_FILE = "clipboard-observer.expected";
    private static final String RESULT_PREFIX = "clipboard-observer-result-";
    private TextView statusView;
    private String pendingRunId;
    private String pendingMode;
    private String pendingExpectedToken;
    private final AtomicBoolean resultWritten = new AtomicBoolean(false);
    private final ExecutorService observerExecutor = Executors.newSingleThreadExecutor();

    private static final class ClipboardSnapshot {
        final String classification;
        final Boolean sensitiveFlag;
        final String ownershipToken;
        final Boolean sensitiveFlagPresent;
        final Boolean ownershipTokenPresent;

        ClipboardSnapshot(String classification, Boolean sensitiveFlag, String ownershipToken,
                          Boolean sensitiveFlagPresent, Boolean ownershipTokenPresent) {
            this.classification = classification;
            this.sensitiveFlag = sensitiveFlag;
            this.ownershipToken = ownershipToken;
            this.sensitiveFlagPresent = sensitiveFlagPresent;
            this.ownershipTokenPresent = ownershipTokenPresent;
        }
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        acceptIntent(getIntent());
        statusView = new TextView(this);
        statusView.setText("Clipboard observation ready");
        statusView.setGravity(Gravity.CENTER);
        setContentView(statusView);
        if (hasWindowFocus()) writePendingResult();
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        acceptIntent(intent);
        if (hasWindowFocus()) writePendingResult();
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) writePendingResult();
    }

    @Override
    protected void onDestroy() {
        observerExecutor.shutdownNow();
        super.onDestroy();
    }

    private void acceptIntent(Intent intent) {
        pendingRunId = intent.getStringExtra(EXTRA_RUN_ID);
        pendingMode = intent.getStringExtra(EXTRA_MODE);
        pendingExpectedToken = intent.getStringExtra(EXTRA_EXPECTED_TOKEN);
        if (pendingMode == null) pendingMode = MODE_OBSERVE;
        resultWritten.set(false);
    }

    private void writePendingResult() {
        if (pendingRunId == null || statusView == null || !resultWritten.compareAndSet(false, true)) return;
        final String runId = pendingRunId;
        final String mode = pendingMode;
        final String expectedToken = pendingExpectedToken;
        final boolean windowFocused = hasWindowFocus();
        observerExecutor.execute(() -> {
            String result = "invalid-run";
            if (Pattern.matches("[A-Za-z0-9_-]{1,64}", runId)) {
                result = observe(runId, mode, expectedToken, windowFocused);
            }
            final String summary = result;
            runOnUiThread(() -> {
                if (statusView != null) statusView.setText("Clipboard observation: " + summary);
            });
        });
    }

    private String observe(String runId, String mode, String expectedToken, boolean windowFocused) {
        String expected = expectedToken == null ? readExpectedToken() : expectedToken;
        ClipboardManager clipboard = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
        ClipboardSnapshot controlSnapshot = null;
        if (MODE_CONTROL_MATCH.equals(mode) || MODE_CONTROL_MISMATCH.equals(mode)
                || MODE_CONTROL_MISSING_SENSITIVE.equals(mode) || MODE_CONTROL_FALSE_SENSITIVE.equals(mode)) {
            controlSnapshot = runCapabilityControl(clipboard, expected, mode);
        }
        ClipboardSnapshot snapshot = readSnapshot(clipboard, expected);
        String cleanupOutcome = "not-requested";
        if (MODE_CLEAR_IF_OWNED.equals(mode)) {
            cleanupOutcome = clearOnlyIfStillOwned(clipboard, expected, snapshot);
            snapshot = readSnapshot(clipboard, expected);
        }
        KeyguardManager keyguard = (KeyguardManager) getSystemService(Context.KEYGUARD_SERVICE);
        boolean locked = keyguard != null && keyguard.isKeyguardLocked();
        try {
            JSONObject record = new JSONObject();
            record.put("runId", runId);
            record.put("elapsedRealtimeMs", SystemClock.elapsedRealtime());
            record.put("observerPid", Process.myPid());
            record.put("classification", snapshot.classification);
            record.put("sensitiveFlag", snapshot.sensitiveFlag == null ? JSONObject.NULL : snapshot.sensitiveFlag);
            record.put("sensitiveFlagPresent", snapshot.sensitiveFlagPresent == null ? JSONObject.NULL : snapshot.sensitiveFlagPresent);
            record.put("ownershipTokenPresent", snapshot.ownershipTokenPresent == null ? JSONObject.NULL : snapshot.ownershipTokenPresent);
            record.put("windowFocused", windowFocused);
            record.put("deviceLocked", locked);
            record.put("capabilityControl", controlSnapshot == null ? "not-run" : controlSnapshot.classification);
            record.put("capabilityControlSensitiveFlag", controlSnapshot == null || controlSnapshot.sensitiveFlag == null
                    ? JSONObject.NULL
                    : controlSnapshot.sensitiveFlag);
            record.put("capabilityControlSensitiveFlagPresent", controlSnapshot == null || controlSnapshot.sensitiveFlagPresent == null
                    ? JSONObject.NULL : controlSnapshot.sensitiveFlagPresent);
            record.put("capabilityControlOwnershipTokenPresent", controlSnapshot == null || controlSnapshot.ownershipTokenPresent == null
                    ? JSONObject.NULL : controlSnapshot.ownershipTokenPresent);
            record.put("cleanupOutcome", cleanupOutcome);
            if (RESULT_TRANSPORT_BROADCAST.equals(getIntent().getStringExtra(EXTRA_RESULT_TRANSPORT))) {
                Intent resultIntent = new Intent(ACTION_OBSERVER_RESULT);
                String resultPackage = getIntent().getStringExtra(EXTRA_RESULT_PACKAGE);
                resultIntent.setPackage(resultPackage == null || resultPackage.isEmpty() ? getPackageName() : resultPackage);
                resultIntent.putExtra(EXTRA_RESULT_JSON, record.toString());
                sendBroadcast(resultIntent);
            } else {
                try (BufferedWriter writer = new BufferedWriter(new OutputStreamWriter(
                        openFileOutput(RESULT_PREFIX + runId + ".json", Context.MODE_PRIVATE)))) {
                    writer.write(record.toString());
                }
            }
        } catch (Exception ignored) {
            return "inaccessible";
        }
        return snapshot.classification;
    }

    private String clearOnlyIfStillOwned(ClipboardManager clipboard, String expected, ClipboardSnapshot snapshot) {
        if (clipboard == null || expected == null || "inaccessible".equals(snapshot.classification)) {
            return "skipped-ownership-unavailable";
        }
        if (!"marker-match".equals(snapshot.classification)) {
            return "skipped-replaced-or-absent";
        }
        try {
            ClipboardSnapshot current = readSnapshot(clipboard, expected);
            if (!expected.equals(current.ownershipToken)) return "skipped-replaced-or-absent";
            clipboard.clearPrimaryClip();
            return "clear-request-submitted";
        } catch (SecurityException | IllegalStateException ignored) {
            return "skipped-ownership-unavailable";
        }
    }

    private String readExpectedToken() {
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(openFileInput(EXPECTED_TOKEN_FILE)))) {
            String token = reader.readLine();
            return token == null || token.isEmpty() ? null : token;
        } catch (Exception ignored) {
            return null;
        }
    }

    private ClipboardSnapshot runCapabilityControl(ClipboardManager clipboard, String expected, String mode) {
        if (clipboard == null || expected == null) return new ClipboardSnapshot("inaccessible", null, null, null, null);
        String token = MODE_CONTROL_MISMATCH.equals(mode)
                ? "deliberately-different-observer-control" : expected;
        try {
            ClipData clip = ClipData.newPlainText("synthetic observer capability control", "");
            PersistableBundle extras = new PersistableBundle();
            extras.putString(TOKEN_KEY, token);
            if (!MODE_CONTROL_MISSING_SENSITIVE.equals(mode)) {
                extras.putBoolean(ClipDescription.EXTRA_IS_SENSITIVE, !MODE_CONTROL_FALSE_SENSITIVE.equals(mode));
            }
            clip.getDescription().setExtras(extras);
            clipboard.setPrimaryClip(clip);
            return readSnapshot(clipboard, expected);
        } catch (SecurityException | IllegalStateException ignored) {
            return new ClipboardSnapshot("inaccessible", null, null, null, null);
        }
    }

    private ClipboardSnapshot readSnapshot(ClipboardManager clipboard, String expected) {
        if (clipboard == null || expected == null) return new ClipboardSnapshot("inaccessible", null, null, null, null);
        try {
            ClipDescription description = clipboard.getPrimaryClipDescription();
            if (description == null) return new ClipboardSnapshot("absent", null, null, null, null);
            PersistableBundle extras = description.getExtras();
            String observed = extras == null ? null : extras.getString(TOKEN_KEY);
            Boolean sensitiveFlag = extras == null
                    ? null
                    : extras.getBoolean(ClipDescription.EXTRA_IS_SENSITIVE, false);
            return new ClipboardSnapshot(
                    expected.equals(observed) ? "marker-match" : "replaced",
                    sensitiveFlag,
                    observed,
                    extras != null && extras.containsKey(ClipDescription.EXTRA_IS_SENSITIVE),
                    extras != null && extras.containsKey(TOKEN_KEY));
        } catch (SecurityException | IllegalStateException ignored) {
            return new ClipboardSnapshot("inaccessible", null, null, null, null);
        }
    }
}
