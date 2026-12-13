set -e
(
test -n "${GS:-}" || { echo "GOOGLE_SERVICES_JSON is not set: push would be disabled"; exit 1; }
printf '%s' "$GS" | base64 -d > src/app/google-services.json
test -s src/app/google-services.json || { echo "google-services.json is empty"; exit 1; }
echo "google-services.json written: $(wc -c < src/app/google-services.json) bytes"
grep -o '"package_name": "[^"]*"' src/app/google-services.json
grep -q 'com.YouSaKinG.app.test' src/app/google-services.json || { echo "test package missing from the Firebase config"; exit 1; }
grep -q 'project_number' src/app/google-services.json || { echo "project_number missing from the Firebase config"; exit 1; }
echo "firebase config ok"

)
