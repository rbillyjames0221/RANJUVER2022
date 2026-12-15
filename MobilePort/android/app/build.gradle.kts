plugins {
    id("com.android.application")
}

android {
    namespace = "com.ranonline.mobile"
    compileSdk = 36
    ndkVersion = "28.2.13676358"

    defaultConfig {
        applicationId = "com.ranonline.mobile"
        minSdk = 26
        targetSdk = 36
        versionCode = 1
        versionName = "0.0.1-bootstrap"
        ndk { abiFilters += listOf("arm64-v8a") }
        externalNativeBuild {
            cmake { cppFlags += listOf("-std=c++20") }
        }
    }
    buildFeatures { prefab = true }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    externalNativeBuild {
        cmake {
            path = file("../../CMakeLists.txt")
            version = "3.22.1"
        }
    }
    packaging {
        jniLibs { useLegacyPackaging = false }
    }
}

dependencies {
    // Official SDL3 AAR with Prefab/native arm64 library and SDLActivity.
    // Intentionally not committed; supply a pinned, checksum-verified file.
    implementation(files("libs/SDL3.aar"))
}
