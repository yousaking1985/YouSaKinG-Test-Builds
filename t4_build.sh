#!/usr/bin/env bash
# Test build for the logo-4 theme: the published 5.4.7 chain, then one patch that adds a
# shiny gold accent and a dark petrol background mode. Test only: no publish, no update URL.
set -e

echo "== unpack the source"
bash official_a_unpack.sh

echo "== firebase config and the FCM guard"
bash official_b_firebase.sh
bash official_c_fcm.sh

echo "== patch chain up to 5.4.7"
bash official_p1.sh
bash official_p2.sh
bash official_p3.sh
W=src/app/src/main/assets/www/index.html
grep -q 'yk-lpbar' "$W" || { echo "chain did not reach 5.4.7"; exit 1; }
echo "chain done: $(md5sum < "$W" | cut -d' ' -f1) $(wc -c < "$W") bytes"

echo "== the logo-4 theme"
PATCH=$(ls t4_patch_*.py | sort -V | tail -1)
echo "patch: $PATCH"
python3 "$PATCH" src/app/src/main/assets/www
grep -q 'id="yk-theme4-js"' "$W" || { echo "theme4: controls missing"; exit 1; }
grep -q 'id="yk-theme4"' "$W" || { echo "theme4: style missing"; exit 1; }
grep -q 'دهبي لامع' "$W" || { echo "theme4: gold chip missing"; exit 1; }
grep -q 'بترولي غامق' "$W" || { echo "theme4: petrol chip missing"; exit 1; }
echo "theme4 applied: $(md5sum < "$W" | cut -d' ' -f1) $(wc -c < "$W") bytes"

echo "== test signing key (the fixed one, so this Test installs over the last Test)"
if [ -n "$FKS" ] && [ -n "$FKP" ]; then
  echo "$FKS" | base64 -d > "$PWD/test.p12"
  P="$FKP"
  echo "signing with the fixed test key"
else
  P=$(openssl rand -hex 16)
  echo "::add-mask::$P"
  keytool -genkeypair -keystore "$PWD/test.p12" -storetype PKCS12 -alias test -keyalg RSA -keysize 2048 -validity 3650 -storepass "$P" -keypass "$P" -dname "CN=YouSaKinG Test"
  echo "no fixed key found: throwaway key"
fi
export TEST_KS="$PWD/test.p12"
export TEST_KS_PASS="$P"

echo "== version"
G=src/app/build.gradle
sed -i -E "s/versionCode +[0-9]+/versionCode $((100750 + ${GITHUB_RUN_NUMBER:-1}))/" $G
sed -i -E "s/versionName +[\"'][^\"']*[\"']/versionName \"5.4.9b-theme${GITHUB_RUN_NUMBER:-1}\"/" $G
grep -n "applicationId\|versionCode\|versionName" $G | cut -c1-90

echo "== build"
(cd src && gradle assembleRelease --no-daemon --stacktrace)

echo "== release"
mkdir -p out
cp src/app/build/outputs/apk/release/*.apk out/YouSaKinG-theme4.apk
sha256sum out/YouSaKinG-theme4.apk
ls -l out/YouSaKinG-theme4.apk
gh release create "test-t$GITHUB_RUN_NUMBER" out/YouSaKinG-theme4.apk --repo "$GITHUB_REPOSITORY" \
  --title "Test t$GITHUB_RUN_NUMBER" --prerelease \
  --notes "Test build on 5.4.7 + the logo-4 theme: a shiny gold accent (دهبي لامع) and a dark petrol background mode (بترولي غامق) that sit next to the existing colours and backgrounds in the customize dialog. Test only." || \
gh release upload "test-t$GITHUB_RUN_NUMBER" out/YouSaKinG-theme4.apk --clobber --repo "$GITHUB_REPOSITORY"
gh release view "test-t$GITHUB_RUN_NUMBER" --repo "$GITHUB_REPOSITORY" --json assets --jq '.assets[] | .name + " " + (.size|tostring)'
