<?php

declare(strict_types=1);

namespace App\Providers;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Infrastructure\Repositories\AdoptedPaymentMethodReader;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantConfigurationSeedReader;
use App\Modules\Reporting\Infrastructure\Repositories\ReportCheckpointSeedReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\DefaultReasonSeedReader;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\ProtectedReasonSeedReader;
use Illuminate\Contracts\Foundation\Application;
use Illuminate\Database\Connection;
use Illuminate\Support\ServiceProvider;

/** Opt-in composition for the offline, read-only onboarding inspection. */
final class OfflineTenantOnboardingServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        $this->app->bind(TenantSeedVerificationReader::class, static function (Application $app): TenantSeedVerificationReader {
            $primary = $app->make(Connection::class);
            $context = $app->make(TenantContext::class);
            $intent = $app->bound(TenantSeedIntent::class) ? $app->make(TenantSeedIntent::class) : null;
            $reasons = new ProtectedReasonSeedReader($context);
            $templates = new DefaultReasonSeedReader($intent);
            $configuration = new TenantConfigurationSeedReader($intent);
            $methods = new AdoptedPaymentMethodReader($primary, $context);
            $checkpoint = new ReportCheckpointSeedReader();
            return new TenantSeedVerificationReader($primary, $context, [
                OnboardingSeedGroup::ProtectedWithdrawalReasons->name => $reasons->inspect(...),
                OnboardingSeedGroup::DefaultReasonTemplates->name => $templates->inspect(...),
                OnboardingSeedGroup::SettingsDefaults->name => $configuration->settings(...),
                OnboardingSeedGroup::MethodAdoption->name => static fn (Connection $db, TenantId $tenant) => $methods->seedState($db, $tenant, $intent),
                // No tenant-specific grant-boundary owner exists in adopted database/07 §4.
                OnboardingSeedGroup::BrandingDefaults->name => $configuration->branding(...),
                OnboardingSeedGroup::ReportCheckpoint->name => $checkpoint->inspect(...),
            ], $intent, requireExistingTenant: true);
        });
    }
}
