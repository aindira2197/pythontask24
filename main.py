class Version:
    def __init__(self, major, minor, patch):
        self.major = major
        self.minor = minor
        self.patch = patch

    def __str__(self):
        return f"{self.major}.{self.minor}.{self.patch}"

    def __eq__(self, other):
        return self.major == other.major and self.minor == other.minor and self.patch == other.patch

    def __lt__(self, other):
        if self.major < other.major:
            return True
        elif self.major == other.major:
            if self.minor < other.minor:
                return True
            elif self.minor == other.minor:
                return self.patch < other.patch
        return False

class API:
    def __init__(self, name, version):
        self.name = name
        self.version = version

    def __str__(self):
        return f"{self.name} - {self.version}"

class VersioningSystem:
    def __init__(self):
        self.versions = []

    def add_version(self, api, version):
        self.versions.append((api, version))

    def get_latest_version(self, api_name):
        latest_version = None
        for api, version in self.versions:
            if api.name == api_name:
                if latest_version is None or version > latest_version[1]:
                    latest_version = (api, version)
        return latest_version

    def get_all_versions(self, api_name):
        versions = []
        for api, version in self.versions:
            if api.name == api_name:
                versions.append(version)
        return versions

def main():
    versioning_system = VersioningSystem()
    api1 = API("API 1", Version(1, 0, 0))
    api2 = API("API 2", Version(2, 0, 0))
    versioning_system.add_version(api1, Version(1, 0, 0))
    versioning_system.add_version(api1, Version(1, 1, 0))
    versioning_system.add_version(api2, Version(2, 0, 0))
    versioning_system.add_version(api1, Version(1, 1, 1))
    print(versioning_system.get_latest_version("API 1"))
    print(versioning_system.get_all_versions("API 1"))

if __name__ == "__main__":
    main()