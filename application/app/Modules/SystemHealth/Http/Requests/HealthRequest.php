<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Support\Facades\Gate;

final class HealthRequest extends FormRequest
{
    public function authorize(): bool { return Gate::allows('view-system-health'); }

    /** @return array<string, list<string>> */
    public function rules(): array { return ['probe' => ['sometimes', 'in:boot']]; }
}
